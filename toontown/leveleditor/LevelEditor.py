from panda3d.core import NodePath, CSDefault, CollisionNode, GeomNode, CollisionTraverser, CollisionHandlerQueue, \
    CollisionRay, PointerData, CollisionEntry, BitMask32, \
    KeyboardButton, Vec3, CollisionPlane, Plane, Point3, Filename
from typing import Dict, Optional, List

from direct.fsm.FSM import FSM
from panda3d.toontown import loadDNAFile, DNAData, DNAGroup, DNAStreet, DNANode

from toontown.leveleditor.LevelEditorData import LevelEditorData
from toontown.leveleditor.LevelEditorGUI import LevelEditorGUI
from toontown.leveleditor.LevelEditorGrid import LevelEditorGrid
from toontown.moviemaker.MovieMakerCamera import MovieMakerCamera
from toontown.toonbase import HotkeySettings


class LevelEditor(FSM):
    gridSnap = [
        2.5,  # POS
        22.5,  # ANGLE
        0.5  # HEIGHT
    ]
    gridSnapState = [
        True,  # POS
        True,  # ANGLE
        True  # SHOW GRID
    ]

    # if specified, this will always be the height insetead of the
    # height of the geometry. especially useful for street building
    lockHeight: bool = False
    propPlaceHeightOffset = 0.0

    def __init__(self):
        FSM.__init__(self, 'MovieMakerFSM')

        self.gui: LevelEditorGUI = LevelEditorGUI(self)
        self.sceneData: LevelEditorData = LevelEditorData(self)

        self.actorLayer: NodePath = base.render.attachNewNode('MovieMaker.actorLayer')

        plane = CollisionPlane(Plane(Vec3(0, 0, 1), Point3(0, 0, 0)))
        planeNode = CollisionNode('collPlane')
        planeNode.addSolid(plane)
        planeNode.setIntoCollideMask(GeomNode.getDefaultCollideMask())
        self.actorLayer.attachNewNode(planeNode)

        self.grid = LevelEditorGrid()
        self.grid.reparentTo(self.actorLayer)
        self.grid.updateGridSize()

        self.camera = MovieMakerCamera()

        self.currentTimestamp: float = 0.0

        self.grabbedActor: Optional[DNANode] = None
        self.selectedActor: Optional[DNAGroup] = None

        self.fakeActor: Optional[NodePath] = None

        # == collisions ==
        self.ccTrav = CollisionTraverser('MovieMaker.ccTrav')
        self.ccQueue = CollisionHandlerQueue()

        pickerNode = CollisionNode('mouseRay')
        pickerNP = base.camera.attachNewNode(pickerNode)
        pickerNode.setFromCollideMask(GeomNode.getDefaultCollideMask())
        pickerNode.setIntoCollideMask(BitMask32.allOff())

        self.pickerRay = CollisionRay()
        pickerNode.addSolid(self.pickerRay)
        self.ccTrav.addCollider(pickerNP, self.ccQueue)
        self.ccTrav.showCollisions(render)


        self.accept('mouse1', self.attemptSelect)
        self.accept(HotkeySettings.ExitActivity.getPressed(), self.__escape)

    def loadEnvironment(self, environmentData: Dict, saveFile: Optional[str] = None):
        self.sceneData.dnaStore.resetTextures()
        self.sceneData.dnaStore.resetDNAGroups()
        self.sceneData.dnaStore.resetDNAVisGroups()
        self.sceneData.dnaStore.resetSuitPoints()
        self.sceneData.dnaStore.resetBattleCells()

        storages: List[str] = environmentData.get('storage_files', [])

        loadDNAFile(self.sceneData.dnaStore, 'phase_4/dna/ttrm_d_strg.dna', CSDefault, 1)

        for storage in storages:
            loadDNAFile(self.sceneData.dnaStore, storage, CSDefault, 1)
            base.loader.tick()

        self.sceneData.dnaData = DNAData('scene_data')
        if not saveFile:
            self.sceneData.createTopLevel(DNAGroup('ttrealms:new_scene'))
            return

        try:
            node: NodePath = loadDNAFile(self.sceneData.dnaStore, Filename.fromOsSpecific(saveFile).cStr(), CSDefault, 1)
        except Exception:
            self.notify.warning(f'Unable to load scene file {saveFile}')
            return

        if node.getNumParents() == 1:
            # If the node already has a parent arc when it's loaded, we must
            # be using the level editor, and we want to preserve that arc.
            newNPToplevel = NodePath(node)
            newNPToplevel.reparentTo(base.hidden)
        else:
            # Otherwise, we should create a new arc for the node.
            newNPToplevel = base.hidden.attachNewNode(node)

        newDNAToplevel = self.sceneData.findDNANode(newNPToplevel)

        self.sceneData.lastLandmarkBlockNumber, needTraverse = self.sceneData.findHighestLandmarkBlock(newDNAToplevel, newNPToplevel)

        if needTraverse:
            self.sceneData.createTopLevel(newDNAToplevel)
        else:
            self.sceneData.createTopLevel(newDNAToplevel, newNPToplevel)

        print(f"Wowee! We've loaded {saveFile}")

    def placeStreet(self, code: str):
        self.ungrabActor()
        newStreet: DNAStreet = DNAStreet(f'{code}_DNARoot')
        newStreet.setCode(code)
        newStreet.setPos(Vec3(0, 0, 20))

        self.createFakeActor(code)
        self.grabActor(newStreet)

    def createFakeActor(self, code: str):
        self.fakeActor: NodePath = self.sceneData.dnaStore.findNode(code).copyTo(self.actorLayer)
        self.fakeActor.setCollideMask(BitMask32.allOff())
        self.fakeActor.setAlphaScale(0.5)

    def grabActor(self, actor: DNANode):
        self.ignore('mouse1')
        self.deselect()
        self.grabbedActor = actor

        self.fakeActor.reparentTo(self.actorLayer)

        self.addTask(self.__moveGrabbedTask, 'moveGrabbedActor')
        self.accept('mouse1', self.finishMoving)

    @staticmethod
    def roundTo(value: float, divisor: float) -> float:
        return round(value / divisor) * divisor

    def __moveGrabbedTask(self, task):
        if not self.grabbedActor:
            return task.done
        if not base.mouseWatcherNode.hasMouse():
            return task.cont

        mouse: PointerData = base.mouseWatcherNode.getMouse()
        self.pickerRay.setFromLens(base.camNode, mouse.getX(), mouse.getY())

        self.ccTrav.traverse(render)
        if self.ccQueue.getNumEntries() > 0:
            self.ccQueue.sortEntries()
            entry: CollisionEntry = self.ccQueue.getEntry(0)
            if entry.hasSurfacePoint():
                pos = entry.getSurfacePoint(render)
                if base.mouseWatcherNode.isButtonDown(KeyboardButton.asciiKey(HotkeySettings.PropGeneratorRotateModifier.get())):
                    self.fakeActor.lookAt(pos[0], pos[1], pos[2])
                    self.fakeActor.setP(0)
                    self.fakeActor.setR(0)
                    if self.gridSnapState[1]:
                        self.fakeActor.setH(self.roundTo(self.fakeActor.getH(), self.gridSnap[1]))
                else:
                    if self.gridSnapState[0]:
                        # todo: movable grid...
                        pos.setX(self.roundTo(pos.getX(), self.gridSnap[0]))
                        pos.setY(self.roundTo(pos.getY(), self.gridSnap[0]))
                        pos.setZ(self.roundTo(pos.getZ(), 0.5))
                    self.fakeActor.setPos(pos)
                    self.grid.setPos(
                        self.roundTo(pos.getX(), self.gridSnap[0]) if not self.gridSnapState[0] else pos.getX(),
                        self.roundTo(pos.getY(), self.gridSnap[0]) if not self.gridSnapState[0] else pos.getY(),
                        pos.getZ()
                    )

        return task.cont

    def finishMoving(self):
        if not self.grabbedActor:
            return
        if not base.mouseWatcherNode.hasMouse():
            return
        self.ignore('mouse1')
        self.removeTask('moveGrabbedActor')

        self.accept('mouse1', self.attemptSelect)

        mouse: PointerData = base.mouseWatcherNode.getMouse()
        self.pickerRay.setFromLens(base.camNode, mouse.getX(), mouse.getY())

        self.ccTrav.traverse(render)
        if self.ccQueue.getNumEntries() > 0:
            self.ccQueue.sortEntries()
            entry: CollisionEntry = self.ccQueue.getEntry(0)
            if entry.hasSurfacePoint():
                pos = entry.getSurfacePoint(render)
                if self.gridSnapState[0]:
                    pos.setX(self.roundTo(pos.getX(), self.gridSnap[0]))
                    pos.setY(self.roundTo(pos.getY(), self.gridSnap[0]))
                    pos.setZ(self.roundTo(pos.getZ(), 0.5))
                self.grabbedActor.setPos(Vec3(pos[0], pos[1], pos[2]))
                self.grabbedActor.setHpr(self.fakeActor.getHpr())
                self.select(self.grabbedActor)
                self.sceneData.initDNANode(self.grabbedActor)
                self.grabbedActor = None

                self.fakeActor.removeNode()

    def attemptSelect(self):
        mouse: PointerData = base.mouseWatcherNode.getMouse()
        self.pickerRay.setFromLens(base.camNode, mouse.getX(), mouse.getY())

        self.ccTrav.traverse(render)
        if self.ccQueue.getNumEntries() > 0:
            self.ccQueue.sortEntries()
            entry: CollisionEntry = self.ccQueue.getEntry(0)
            dnaNode = self.sceneData.findDNANode(entry.getIntoNodePath())
            lastNode = entry.getIntoNodePath()
            attemptsLeft = 10
            while dnaNode is None and attemptsLeft > 0:
                attemptsLeft -= 1
                dnaNode = self.sceneData.findDNANode(lastNode.getParent())
                lastNode = lastNode.getParent()
            print(f"Found DNA Node: {dnaNode}")
            if dnaNode:
                self.select(dnaNode)

    def select(self, dnaNode: DNAGroup):
        self.selectedActor = dnaNode
        print(f'Selected -> {dnaNode}')
        #self.selectedActor.openEditor()

    def deselect(self):
        if self.selectedActor:
            #self.selectedActor.closeEditor()
            self.selectedActor = None

    def ungrabActor(self):
        if self.grabbedActor:
            self.removeTask('moveGrabbedActor')
            self.fakeActor.removeNode()
            self.fakeActor = None
            self.grabbedActor = None
            self.accept('mouse1', self.attemptSelect)

    def __escape(self):
        self.ungrabActor()
        self.deselect()

    def screenshot(self):
        base.aspect2d.hide()
        base.takeScreenShot()
        base.aspect2d.show()
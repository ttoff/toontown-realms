"""
The holder of each movie maker scene,
includes basically everything
"""
from typing import Dict, Any, List, Optional, Type, Tuple

from direct.interval.FunctionInterval import Func
from direct.interval.Interval import Interval
from direct.interval.MetaInterval import Parallel
from panda3d.core import Vec3, NodePath

from panda3d.toontown import DNAData, DNANode, DNAGroup, DNAStreet, DNAStorage

from toontown.leveleditor import LevelEditorGlobals
from toontown.leveleditor.LevelEditorActor import LevelEditorActor
from toontown.leveleditor.LevelEditorGlobals import DNAGetClassType, DNA_LANDMARK_BUILDING, DNA_FLAT_BUILDING, DNAClassEqual
from toontown.moviemaker.MovieMakerActor import MovieMakerActor

NODE_SET_POS = "ivNode_setPos"
NODE_LERP_POS = "ivNode_posInterval"

ACTOR_LOOP_ANIM = "ivNode__actor__loop"


class LevelEditorData:

    def __init__(self, movieMaker):
        self.hashToActors: Dict[str, LevelEditorActor] = {}
        self.editor = movieMaker
        self.dnaStore = DNAStorage()

        self.dnaData = DNAData('level_data')

        self.dnaTopLevel: Optional[DNAGroup] = None
        self.npTopLevel: Optional[NodePath] = None
        self.activeDNAParent: Optional[DNAGroup] = None
        self.activeNPParent: Optional[NodePath] = None
        self.vgParent: Optional[NodePath] = None
        self.suitPointTopLevel: Optional[NodePath] = None

        self.lastLandmarkBlockNumber: int = 0

    def getCatalogCode(self, category: str, index: int) -> str:
        return self.dnaStore.getCatalogCode(category, index)

    def getCatalogCodes(self, category: str) -> List[str]:
        numCodes = self.dnaStore.getNumCatalogCodes(category)
        codes = []
        for i in range(numCodes):
            codes.append(self.dnaStore.getCatalogCode(category, i))
        return codes

    def createTopLevel(self, dnaNode: DNAGroup, nodePath: Optional[NodePath] = None):
        self.dnaTopLevel = dnaNode
        self.dnaData.add(self.dnaTopLevel)

        if nodePath:
            self.npTopLevel = nodePath
            self.npTopLevel.reparentTo(self.editor.actorLayer)
        else:
            self.npTopLevel = self.dnaTopLevel.traverse(self.editor.actorLayer, self.dnaStore, 1)

        self.activeDNAParent = self.dnaTopLevel
        self.activeNPParent = self.npTopLevel

        #self.addStreetAtOrigin(self.getCatalogCode('street', 3))

    def initDNANode(self, dnaNode: DNAGroup):
        self.initNodePath(dnaNode)

    def initNodePath(self, dnaNode: DNAGroup):
        nodeClass: Type[DNAGroup] = DNAGetClassType(dnaNode)
        self.activeDNAParent.add(dnaNode)
        try:
            newNodePath = dnaNode.traverse(self.activeNPParent, self.dnaStore, 1)
        except Exception as error:
            print(error)
            self.editor.notify.warning("Error while adding: %s" % dnaNode)
            return

    def addStreetAtOrigin(self, streetType: str):
        newStreet: DNAStreet = DNAStreet(f'{streetType}_DNARoot')
        newStreet.setCode(streetType)
        newStreet.setPos(Vec3(0))
        newStreet.setHpr(Vec3(0))
        self.initDNANode(newStreet)

    def findDNANode(self, nodePath: Optional[NodePath]) -> Optional[DNAGroup]:
        if nodePath:
            return self.dnaStore.findDNAGroup(nodePath.node())
        else:
            return None

    def findHighestLandmarkBlock(self, dnaRoot: DNAGroup, npRoot: NodePath) -> Tuple[int, bool]:
        npc = npRoot.findAllMatches("**/*:toon_landmark_*")
        highest = 0
        for i in range(npc.getNumPaths()):
            path = npc.getPath(i)
            block = path.getName()
            block = int(block[2:block.find(':')])
            if block > highest:
                highest = block
        # Make a list of flat building names, outside of the
        # recursive function:
        flatNames = ['random'] + LevelEditorGlobals.BUILDING_TYPES
        flatNames = [n + '_DNARoot' for n in flatNames]
        # Search/recurse the dna:
        newHighest = self.convertToLandmarkBlocks(highest, dnaRoot, flatNames)

        needToTraverse = (highest != newHighest)
        return newHighest, needToTraverse

    def convertToLandmarkBlocks(self, block: int, dnaRoot: DNAGroup, flatNames: List[str]) -> int:
        """
        Find all the buildings without landmark blocks and
        assign them one.
        """
        for i in range(dnaRoot.getNumChildren()):
            child = dnaRoot.at(i)
            if DNAClassEqual(child, DNA_LANDMARK_BUILDING):
                # Landmark buildings:
                name = child.getName()
                if name.find('toon_landmark_') == 0:
                    block = block + 1
                    child.setName('tb' + str(block) + ':' + name)
            elif DNAClassEqual(child, DNA_FLAT_BUILDING):
                # Flat buildings:
                name = child.getName()
                if name in flatNames:
                    child.setName('tb0:' + name)
            else:
                block = self.convertToLandmarkBlocks(block, child, flatNames)
        return block
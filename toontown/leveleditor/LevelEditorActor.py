from direct.gui import DirectGuiGlobals
from panda3d.core import TextNode
from typing import List, Optional

from direct.gui.DirectButton import DirectButton
from direct.gui.DirectFrame import DirectFrame
from direct.gui.OnscreenText import OnscreenText
from direct.interval.LerpInterval import LerpPosInterval
from panda3d.toontown import DNAStreet, DNAProp, DNAGroup

from otp.otpgui import OTPGUIUtils
from toontown.moviemaker.MovieMakerGUI import MovieMakerGUI


class LevelEditorActor(DNAGroup):

    def __init__(self, scene):
        self.scene = scene
        self.gui: Optional[DirectFrame] = None
        self.nodeHash = 'base actor this cant be used'
        self.guiTabs: List[DirectFrame] = []

    def getHash(self) -> str:
        return self.nodeHash

    def openEditor(self):
        guiModel = MovieMakerGUI.gui

        self.gui = DirectFrame(
                relief = None,
                parent = base.a2dTopRight,
                pos = (-0.35, 0, -0.6),
                image = guiModel.find('**/actor_editor_bg'),
                image_scale = OTPGUIUtils.getImageScale(646, 932),
                state = DirectGuiGlobals.NORMAL
        )

        LerpPosInterval(self.gui, 0.2, pos = (-0.35, 0, -0.6), startPos = (.35, 0, -0.6), blendType = 'easeOut').start()

        self.title = OnscreenText(
                text = self.__class__.__name__, # temp: actually localize it
                pos = (-0.32, .44),
                align = TextNode.ALeft,
                scale = 0.05,
                parent = self.gui
        )
        self.closeBtn = DirectButton(
                relief = None,
                parent = self.gui,
                pos = (.3, 0, .46),
                image = guiModel.find('**/tab_close'),
                scale = 0.05,
                command = self.__closeEditor
        )
        self.moveButton = DirectButton(
                relief = None,
                parent = self.gui,
                pos = (-.3, 0, -.46),
                image = guiModel.find('**/actor_move'),
                scale = 0.05,
                command = self.scene.grabActor,
                extraArgs = [self]
        )

        self.mainTab = DirectFrame(
                relief = None,
                parent = self.gui
        )
        self.guiTabs.append(self.mainTab)

        self.mainTabBtn = DirectButton(
                relief = None,
                parent = self.gui,
                pos = (-.25, 0, .5385),
                image = guiModel.find('**/actor_tab_main'),
                image_scale = OTPGUIUtils.getImageScale(105, 87),
                scale = 0.08,
                command = self.setTab,
                extraArgs = [self.mainTab]
        )

    def setTab(self, frame):
        for tab in self.guiTabs:
            tab.show() if tab == frame else tab.hide()

    def __closeEditor(self):
        self.scene.deselect()
        self.closeEditor()

    def closeEditor(self):
        self.gui.destroy()
        self.guiTabs = []


class LEPropActor(LevelEditorActor, DNAProp):

    def __init__(self, scene):
        LevelEditorActor.__init__(self, scene)


class LEStreetActor(LevelEditorActor, DNAStreet):
    def __init__(self, scene):
        LevelEditorActor.__init__(self, scene)

# LevelEditorGlobal
# Created by drewc Aug 15, 2024
from panda3d.toontown import DNAGroup, DNACornice, DNADoor, DNAFlatDoor, DNAFlatBuilding, DNANode, DNAVisGroup, DNAAnimBuilding, DNALandmarkBuilding, DNAProp, DNAAnimProp, \
    DNAInteractiveProp, DNASign, DNASignBaseline, DNASignText, DNASignGraphic, DNAStreet, DNAWall, DNAWindows

DNA_CORNICE = DNACornice.getClassType()
DNA_DOOR = DNADoor.getClassType()
DNA_FLAT_DOOR = DNAFlatDoor.getClassType()
DNA_FLAT_BUILDING = DNAFlatBuilding.getClassType()
DNA_NODE = DNANode.getClassType()
DNA_GROUP = DNAGroup.getClassType()
DNA_VIS_GROUP = DNAVisGroup.getClassType()
DNA_LANDMARK_BUILDING = DNALandmarkBuilding.getClassType()
DNA_ANIM_BUILDING = DNAAnimBuilding.getClassType()
DNA_PROP = DNAProp.getClassType()
DNA_ANIM_PROP = DNAAnimProp.getClassType()
DNA_INTERACTIVE_PROP = DNAInteractiveProp.getClassType()
DNA_SIGN = DNASign.getClassType()
DNA_SIGN_BASELINE = DNASignBaseline.getClassType()
DNA_SIGN_TEXT = DNASignText.getClassType()
DNA_SIGN_GRAPHIC = DNASignGraphic.getClassType()
DNA_STREET = DNAStreet.getClassType()
DNA_WALL = DNAWall.getClassType()
DNA_WINDOWS = DNAWindows.getClassType()


def DNAGetClassType(dnaObject: DNAGroup):
    return dnaObject.__class__.getClassType()

def DNAClassEqual(dnaObject, classType):
    return DNAGetClassType(dnaObject) == classType

BUILDING_TYPES = ['10_10', '20', '10_20', '20_10', '10_10_10',
                  '4_21', '3_22', '4_13_8', '3_13_9', '10',
                  '12_8', '13_9_8', '4_10_10', '4_10', '4_20',
                  ]
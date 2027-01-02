"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.pictureToolEvents.pictureToolEvent import *
from classes.tools.qtTools.pictureTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_pictureToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PictureToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PictureToolEvent
    target = ToolTarget(PictureTool)

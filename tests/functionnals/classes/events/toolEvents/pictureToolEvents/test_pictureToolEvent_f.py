"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.pictureToolEvents.pictureToolEvent import *
from classes.tools.qtTools.pictureTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_pictureToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PictureToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PictureToolEvent
    target = ToolTarget(PictureTool)

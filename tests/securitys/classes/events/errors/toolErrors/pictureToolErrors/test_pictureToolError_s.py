"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.pictureToolErrors.pictureToolError import *
from classes.tools.qtTools.pictureTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_pictureToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PictureToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PictureToolError
    target = ToolTarget(PictureTool)

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.pictureToolErrors.pictureToolError import *
from classes.tools.qtTools.pictureTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_pictureToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PictureToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PictureToolError
    target = ToolTarget(PictureTool)

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.modToolErrors.modToolError import *
from classes.tools.modTools.modTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_modToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModToolError
    target = ToolTarget(ModTool)

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.modToolErrors.modToolError import *
from classes.tools.modTools.modTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_modToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModToolError
    target = ToolTarget(ModTool)

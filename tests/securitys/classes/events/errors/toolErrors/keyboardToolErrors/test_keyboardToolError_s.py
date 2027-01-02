"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.keyboardToolErrors.keyboardToolError import *
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_keyboardToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the KeyboardToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = KeyboardToolError
    target = ToolTarget(KeyboardTool)

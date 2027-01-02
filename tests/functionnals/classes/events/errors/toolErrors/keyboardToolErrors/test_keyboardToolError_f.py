"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.keyboardToolErrors.keyboardToolError import *
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_keyboardToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the KeyboardToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = KeyboardToolError
    target = ToolTarget(KeyboardTool)

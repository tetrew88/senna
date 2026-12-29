"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.passwordToolErrors.passwordToolError import *
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_passwordToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PasswordToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PasswordToolError
    target = ToolTarget(PasswordTool)

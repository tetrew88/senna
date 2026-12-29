"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.passwordToolErrors.passwordToolError import *
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_passwordToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PasswordToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PasswordToolError
    target = ToolTarget(PasswordTool)

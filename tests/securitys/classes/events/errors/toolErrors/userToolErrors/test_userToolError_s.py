"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.userToolErrors.userToolError import *
from classes.tools.userTools.userTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_userToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserToolError
    target = ToolTarget(UserTool)

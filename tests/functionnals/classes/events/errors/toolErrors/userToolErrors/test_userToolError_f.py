"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.userToolErrors.userToolError import *
from classes.tools.userTools.userTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_userToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserToolError
    target = ToolTarget(UserTool)

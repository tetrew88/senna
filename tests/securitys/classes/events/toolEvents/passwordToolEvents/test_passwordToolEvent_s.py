"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.passwordToolEvents.passwordToolEvent import *
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_passwordToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PasswordToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PasswordToolEvent
    target = ToolTarget(PasswordTool)

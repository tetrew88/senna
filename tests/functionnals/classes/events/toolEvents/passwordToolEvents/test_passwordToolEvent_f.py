"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.passwordToolEvents.passwordToolEvent import *
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_passwordToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PasswordToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PasswordToolEvent
    target = ToolTarget(PasswordTool)

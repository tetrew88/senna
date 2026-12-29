"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.userToolEvents.userToolEvent import *
from classes.tools.userTools.userTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_userToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserToolEvent
    target = ToolTarget(UserTool)

"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.userToolEvents.userToolEvent import *
from classes.tools.userTools.userTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_userToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserToolEvent
    target = ToolTarget(UserTool)

"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolStateEvent
    target = ToolTarget()

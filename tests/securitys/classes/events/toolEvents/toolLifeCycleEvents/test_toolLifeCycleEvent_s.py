"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolLifeCycleEvent
    target = ToolTarget()

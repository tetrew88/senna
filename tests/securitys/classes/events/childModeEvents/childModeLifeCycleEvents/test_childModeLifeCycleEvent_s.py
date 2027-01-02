"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeLifeCycleEvent
    target = ChildModeTarget()

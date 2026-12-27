"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemLifeCycleEvent
    target = SystemTarget()

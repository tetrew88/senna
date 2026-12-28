"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModLifeCycleEvent
    target = ModTarget()

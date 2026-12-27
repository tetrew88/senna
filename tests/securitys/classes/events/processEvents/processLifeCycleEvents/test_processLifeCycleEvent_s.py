"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessLifeCycleEvent
    target = ProcessTarget()

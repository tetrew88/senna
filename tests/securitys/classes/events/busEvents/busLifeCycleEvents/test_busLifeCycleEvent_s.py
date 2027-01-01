"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_busLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusLifeCycleEvent
    target = BusTarget()

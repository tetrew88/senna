"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventLifeCycleEvent
    target = EventTarget()

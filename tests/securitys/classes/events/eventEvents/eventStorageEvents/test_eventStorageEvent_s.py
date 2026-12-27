"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventStorageEvent
    target = EventTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventSaved
    target = EventTarget()

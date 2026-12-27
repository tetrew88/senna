"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventComparisonEvent
    target = EventTarget()

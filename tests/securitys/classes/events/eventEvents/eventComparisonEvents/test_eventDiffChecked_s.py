"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventDiffChecked
    target = EventTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventEqualityChecked
    target = EventTarget()

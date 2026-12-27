"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventComparisonEvents.eventEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventEqualityChecked
    target = EventTarget()

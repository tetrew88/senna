"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessComparisonEvent
    target = PersonAccessTarget()

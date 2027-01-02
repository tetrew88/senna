"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessComparisonEvent
    target = PersonAccessTarget()

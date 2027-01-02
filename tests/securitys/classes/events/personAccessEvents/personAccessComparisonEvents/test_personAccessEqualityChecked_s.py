"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessEqualityChecked
    target = PersonAccessTarget()

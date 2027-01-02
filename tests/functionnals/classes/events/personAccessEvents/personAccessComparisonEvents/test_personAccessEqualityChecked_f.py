"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessEqualityChecked
    target = PersonAccessTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personComparisonEvents.personEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonEqualityChecked
    target = PersonTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceEqualityChecked
    target = PersonPreferenceTarget()

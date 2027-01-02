"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceEqualityChecked
    target = PersonPreferenceTarget()

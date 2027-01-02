"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.personPreferenceComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceComparisonError
    target = PersonPreferenceTarget()

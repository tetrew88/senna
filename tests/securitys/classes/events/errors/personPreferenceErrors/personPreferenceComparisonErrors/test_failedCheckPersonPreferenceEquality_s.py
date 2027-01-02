"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.failedCheckPersonPreferenceEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonPreferenceEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonPreferenceEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonPreferenceEquality
    target = PersonPreferenceTarget()

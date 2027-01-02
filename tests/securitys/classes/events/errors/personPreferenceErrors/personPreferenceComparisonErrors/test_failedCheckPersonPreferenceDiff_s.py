"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.failedCheckPersonPreferenceDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonPreferenceDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonPreferenceDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonPreferenceDiff
    target = PersonPreferenceTarget()

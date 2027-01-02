"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.failedCheckPersonPreferenceEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonPreferenceEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonPreferenceEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonPreferenceEquality
    target = PersonPreferenceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.personPreferenceComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceComparisonError
    target = PersonPreferenceTarget()

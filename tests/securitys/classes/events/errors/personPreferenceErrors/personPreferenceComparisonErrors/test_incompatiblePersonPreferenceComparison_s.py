"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.incompatiblePersonPreferenceComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatiblePersonPreferenceComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatiblePersonPreferenceComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatiblePersonPreferenceComparison
    target = PersonPreferenceTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.incompatiblePersonPreferenceComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatiblePersonPreferenceComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatiblePersonPreferenceComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatiblePersonPreferenceComparison
    target = PersonPreferenceTarget()

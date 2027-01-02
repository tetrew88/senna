"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.incompatiblePersonComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatiblePersonComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatiblePersonComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatiblePersonComparison
    target = PersonTarget()

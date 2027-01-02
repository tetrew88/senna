"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.incompatiblePersonAuthorizationComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatiblePersonAuthorizationComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatiblePersonAuthorizationComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatiblePersonAuthorizationComparison
    target = PersonAuthorizationTarget()

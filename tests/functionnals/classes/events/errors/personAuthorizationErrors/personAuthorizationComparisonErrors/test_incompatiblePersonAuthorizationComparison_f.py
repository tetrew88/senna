"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.incompatiblePersonAuthorizationComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatiblePersonAuthorizationComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatiblePersonAuthorizationComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatiblePersonAuthorizationComparison
    target = PersonAuthorizationTarget()

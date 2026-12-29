"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.incompatibleUserComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleUserComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleUserComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleUserComparison
    target = UserTarget()

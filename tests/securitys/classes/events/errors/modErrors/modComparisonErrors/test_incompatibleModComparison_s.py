"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.incompatibleModComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleModComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleModComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleModComparison
    target = ModTarget()

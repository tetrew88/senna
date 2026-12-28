"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.incompatibleModComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleModComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleModComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleModComparison
    target = ModTarget()

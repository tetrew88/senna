"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.incompatiblePersonAccessComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatiblePersonAccessComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatiblePersonAccessComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatiblePersonAccessComparison
    target = PersonAccessTarget()

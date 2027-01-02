"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.incompatiblePersonAccessComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatiblePersonAccessComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatiblePersonAccessComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatiblePersonAccessComparison
    target = PersonAccessTarget()

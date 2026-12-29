"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.incompatibleUserComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleUserComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleUserComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleUserComparison
    target = UserTarget()

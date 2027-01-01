"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.incompatibleUserRightComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleUserRightComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleUserRightComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleUserRightComparison
    target = UserRightTarget()

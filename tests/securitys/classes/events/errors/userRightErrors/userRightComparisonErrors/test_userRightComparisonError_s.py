"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.userRightComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightComparisonError
    target = UserRightTarget()

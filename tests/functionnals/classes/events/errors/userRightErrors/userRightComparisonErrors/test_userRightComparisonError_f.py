"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.userRightComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightComparisonError
    target = UserRightTarget()

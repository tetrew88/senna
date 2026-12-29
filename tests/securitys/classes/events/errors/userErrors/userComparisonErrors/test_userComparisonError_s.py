"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.userComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserComparisonError
    target = UserTarget()

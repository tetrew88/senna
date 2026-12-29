"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.userComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserComparisonError
    target = UserTarget()

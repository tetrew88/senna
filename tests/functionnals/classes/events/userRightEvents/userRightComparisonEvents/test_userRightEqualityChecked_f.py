"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightEqualityChecked
    target = UserRightTarget()

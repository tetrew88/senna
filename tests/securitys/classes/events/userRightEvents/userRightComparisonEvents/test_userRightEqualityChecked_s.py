"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightEqualityChecked
    target = UserRightTarget()

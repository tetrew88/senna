"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightDiffChecked
    target = UserRightTarget()

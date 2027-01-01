"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightDiffChecked
    target = UserRightTarget()

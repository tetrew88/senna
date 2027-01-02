"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightOperationEvents.userRightMinimumAgeChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightMinimumAgeChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightMinimumAgeChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightMinimumAgeChanged
    target = UserRightTarget()

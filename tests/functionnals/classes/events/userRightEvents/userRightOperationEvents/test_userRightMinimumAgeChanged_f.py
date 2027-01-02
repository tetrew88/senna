"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightOperationEvents.userRightMinimumAgeChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightMinimumAgeChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightMinimumAgeChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightMinimumAgeChanged
    target = UserRightTarget()

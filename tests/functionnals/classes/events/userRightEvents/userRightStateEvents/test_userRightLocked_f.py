"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightLocked
    target = UserRightTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightUnlocked
    target = UserRightTarget()

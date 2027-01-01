"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightUnlocked
    target = UserRightTarget()

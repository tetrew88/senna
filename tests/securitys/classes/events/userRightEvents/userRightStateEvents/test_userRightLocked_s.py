"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightLocked
    target = UserRightTarget()

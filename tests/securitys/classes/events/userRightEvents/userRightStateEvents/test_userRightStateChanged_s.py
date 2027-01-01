"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightStateChanged
    target = UserRightTarget()

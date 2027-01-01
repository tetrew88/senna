"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightPriorityChanged
    target = UserRightTarget()

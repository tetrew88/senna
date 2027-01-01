"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightPriorityChanged
    target = UserRightTarget()

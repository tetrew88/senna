"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightStateChanged
    target = UserRightTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightExpired
    target = UserRightTarget()

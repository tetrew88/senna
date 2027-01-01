"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightExpired
    target = UserRightTarget()

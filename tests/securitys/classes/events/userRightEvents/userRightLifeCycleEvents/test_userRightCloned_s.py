"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightCloned
    target = UserRightTarget()

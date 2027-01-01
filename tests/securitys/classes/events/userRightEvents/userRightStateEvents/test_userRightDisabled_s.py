"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightDisabled
    target = UserRightTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightDisabled
    target = UserRightTarget()

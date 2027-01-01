"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightCloned
    target = UserRightTarget()

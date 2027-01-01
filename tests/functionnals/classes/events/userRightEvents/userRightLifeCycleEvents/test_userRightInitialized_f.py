"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightInitialized
    target = UserRightTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightInitialized
    target = UserRightTarget()

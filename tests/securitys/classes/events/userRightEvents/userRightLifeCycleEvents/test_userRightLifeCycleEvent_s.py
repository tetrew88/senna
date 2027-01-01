"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightLifeCycleEvent
    target = UserRightTarget()

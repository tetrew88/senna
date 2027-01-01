"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightLifeCycleEvent
    target = UserRightTarget()

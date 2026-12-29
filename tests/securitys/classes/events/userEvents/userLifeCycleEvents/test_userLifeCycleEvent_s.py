"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserLifeCycleEvent
    target = UserTarget()

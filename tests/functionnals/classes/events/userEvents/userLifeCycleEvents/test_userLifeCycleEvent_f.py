"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserLifeCycleEvent
    target = UserTarget()

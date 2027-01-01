"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightStateEvent
    target = UserRightTarget()

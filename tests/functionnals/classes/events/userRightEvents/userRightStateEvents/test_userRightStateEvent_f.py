"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightStateEvent
    target = UserRightTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightEvent
    target = UserRightTarget()

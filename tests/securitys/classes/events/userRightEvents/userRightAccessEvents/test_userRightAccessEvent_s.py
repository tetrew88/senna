"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightAccessEvents.userRightAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightAccessEvent
    target = UserRightTarget()

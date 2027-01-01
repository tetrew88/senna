"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightOperationEvents.userRightOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightOperationEvent
    target = UserRightTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightSerializationEvent
    target = UserRightTarget()

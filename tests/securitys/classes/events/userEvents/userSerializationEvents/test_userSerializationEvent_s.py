"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserSerializationEvent
    target = UserTarget()

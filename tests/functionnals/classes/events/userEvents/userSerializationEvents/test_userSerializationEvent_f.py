"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserSerializationEvent
    target = UserTarget()

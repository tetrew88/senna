"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightSerializationEvent
    target = UserRightTarget()

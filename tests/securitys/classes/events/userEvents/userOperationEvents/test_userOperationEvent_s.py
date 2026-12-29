"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserOperationEvent
    target = UserTarget()

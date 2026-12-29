"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserStateEvent
    target = UserTarget()

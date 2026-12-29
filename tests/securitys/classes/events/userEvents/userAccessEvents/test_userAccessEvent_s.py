"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserAccessEvent
    target = UserTarget()

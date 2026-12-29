"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserStorageEvent
    target = UserTarget()

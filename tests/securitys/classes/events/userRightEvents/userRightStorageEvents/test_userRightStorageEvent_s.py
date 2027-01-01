"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightStorageEvent
    target = UserRightTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightStorageEvent
    target = UserRightTarget()

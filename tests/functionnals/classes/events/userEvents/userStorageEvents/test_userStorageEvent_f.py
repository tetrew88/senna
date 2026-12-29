"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserStorageEvent
    target = UserTarget()

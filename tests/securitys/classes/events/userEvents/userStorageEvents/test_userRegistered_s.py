"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRegistered
    target = UserTarget()

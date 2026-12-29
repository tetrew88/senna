"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_userUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserUnregistered
    target = UserTarget()

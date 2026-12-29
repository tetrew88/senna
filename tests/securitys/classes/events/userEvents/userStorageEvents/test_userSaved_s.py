"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_userSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserSaved
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userSessionUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserSessionUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserSessionUnlocked
    target = UserTarget()

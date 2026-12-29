"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserUnlocked
    target = UserTarget()

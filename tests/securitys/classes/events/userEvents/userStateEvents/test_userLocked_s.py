"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserLocked
    target = UserTarget()

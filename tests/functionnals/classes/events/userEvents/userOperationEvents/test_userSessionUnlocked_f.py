"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userSessionUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserSessionUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserSessionUnlocked
    target = UserTarget()

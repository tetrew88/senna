"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserUnlocked
    target = UserTarget()

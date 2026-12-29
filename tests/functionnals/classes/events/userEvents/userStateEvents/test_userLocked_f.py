"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserLocked
    target = UserTarget()

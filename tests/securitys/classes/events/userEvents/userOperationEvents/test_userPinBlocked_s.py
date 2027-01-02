"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinBlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userPinBlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserPinBlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserPinBlocked
    target = UserTarget()

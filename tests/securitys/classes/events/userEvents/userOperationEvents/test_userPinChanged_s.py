"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userPinChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserPinChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserPinChanged
    target = UserTarget()

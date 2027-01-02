"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_userPinRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserPinRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserPinRemoved
    target = UserTarget()

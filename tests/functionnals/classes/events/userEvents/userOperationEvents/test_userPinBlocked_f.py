"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinBlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userPinBlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserPinBlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserPinBlocked
    target = UserTarget()

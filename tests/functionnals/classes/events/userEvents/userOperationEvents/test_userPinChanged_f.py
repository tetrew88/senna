"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userPinChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserPinChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserPinChanged
    target = UserTarget()

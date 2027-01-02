"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPinRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_userPinRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserPinRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserPinRemoved
    target = UserTarget()

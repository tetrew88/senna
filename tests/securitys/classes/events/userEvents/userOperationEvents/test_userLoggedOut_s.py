"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userLoggedOut import *
from tests.commons.commonTargetEventTests_s import *

class Test_userLoggedOut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserLoggedOut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserLoggedOut
    target = UserTarget()

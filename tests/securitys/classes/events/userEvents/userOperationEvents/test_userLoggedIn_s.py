"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userLoggedIn import *
from tests.commons.commonTargetEventTests_s import *

class Test_userLoggedIn_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserLoggedIn

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserLoggedIn
    target = UserTarget()

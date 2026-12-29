"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userLoggedIn import *
from tests.commons.commonTargetEventTests_f import *

class Test_userLoggedIn_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserLoggedIn

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserLoggedIn
    target = UserTarget()

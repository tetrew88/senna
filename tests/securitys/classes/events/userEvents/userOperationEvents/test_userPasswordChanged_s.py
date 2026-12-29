"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPasswordChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userPasswordChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserPasswordChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserPasswordChanged
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPasswordChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userPasswordChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserPasswordChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserPasswordChanged
    target = UserTarget()

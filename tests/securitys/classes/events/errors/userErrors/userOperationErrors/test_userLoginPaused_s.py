"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userLoginPaused import *
from tests.commons.commonTargetEventTests_s import *

class Test_userLoginPaused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserLoginPaused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserLoginPaused
    target = UserTarget()

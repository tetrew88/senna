"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userLoginPaused import *
from tests.commons.commonTargetEventTests_f import *

class Test_userLoginPaused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserLoginPaused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserLoginPaused
    target = UserTarget()

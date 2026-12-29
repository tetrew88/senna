"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedLoginUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoginUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoginUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoginUser
    target = UserTarget()

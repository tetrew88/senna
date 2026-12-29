"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedLockUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockUser
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedLockUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockUser
    target = UserTarget()

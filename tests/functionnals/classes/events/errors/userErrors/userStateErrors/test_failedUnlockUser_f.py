"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedUnlockUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockUser
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedRegisterUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterUser
    target = UserTarget()

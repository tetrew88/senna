"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedRegisterUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterUser
    target = UserTarget()

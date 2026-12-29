"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedUnregisterUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterUser
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedUnregisterUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterUser
    target = UserTarget()

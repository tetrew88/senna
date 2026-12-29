"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedSaveUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveUser
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedSaveUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveUser
    target = UserTarget()

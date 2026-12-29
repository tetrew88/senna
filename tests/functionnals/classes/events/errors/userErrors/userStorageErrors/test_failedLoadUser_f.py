"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedLoadUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadUser
    target = UserTarget()

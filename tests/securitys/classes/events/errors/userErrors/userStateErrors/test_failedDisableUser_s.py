"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedDisableUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableUser
    target = UserTarget()

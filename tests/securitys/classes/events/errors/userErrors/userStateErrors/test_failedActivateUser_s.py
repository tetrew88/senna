"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedActivateUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateUser
    target = UserTarget()

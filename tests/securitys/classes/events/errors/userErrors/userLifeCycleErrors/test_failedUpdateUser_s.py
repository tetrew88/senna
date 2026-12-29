"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedUpdateUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUser
    target = UserTarget()

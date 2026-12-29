"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedCreateUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateUser
    target = UserTarget()

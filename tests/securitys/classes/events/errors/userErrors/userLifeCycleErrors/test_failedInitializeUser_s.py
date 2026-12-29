"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedInitializeUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeUser
    target = UserTarget()

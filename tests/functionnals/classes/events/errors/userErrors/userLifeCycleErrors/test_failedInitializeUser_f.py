"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedInitializeUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeUser
    target = UserTarget()

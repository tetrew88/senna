"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedUpdateUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUser
    target = UserTarget()

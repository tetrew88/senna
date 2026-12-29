"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedLoginUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoginUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoginUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoginUser
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedDisableUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableUser
    target = UserTarget()

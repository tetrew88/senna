"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedActivateUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateUser
    target = UserTarget()

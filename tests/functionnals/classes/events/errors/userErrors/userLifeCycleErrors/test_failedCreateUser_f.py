"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedCreateUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateUser
    target = UserTarget()

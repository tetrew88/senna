"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.failedSerializeUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeUser
    target = UserTarget()

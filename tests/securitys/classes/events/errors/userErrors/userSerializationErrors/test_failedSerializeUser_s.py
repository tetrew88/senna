"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.failedSerializeUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeUser
    target = UserTarget()

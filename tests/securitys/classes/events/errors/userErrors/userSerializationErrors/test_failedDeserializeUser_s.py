"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.failedDeserializeUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeUser
    target = UserTarget()

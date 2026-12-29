"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.failedDeserializeUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeUser
    target = UserTarget()

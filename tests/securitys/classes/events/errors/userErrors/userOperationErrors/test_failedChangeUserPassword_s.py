"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPassword import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserPassword_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserPassword

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserPassword
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPassword import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserPassword_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserPassword

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserPassword
    target = UserTarget()

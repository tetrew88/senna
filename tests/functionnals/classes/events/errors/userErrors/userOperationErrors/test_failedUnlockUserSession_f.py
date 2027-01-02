"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedUnlockUserSession import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockUserSession_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockUserSession

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockUserSession
    target = UserTarget()

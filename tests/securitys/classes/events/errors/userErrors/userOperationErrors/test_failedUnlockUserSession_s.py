"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedUnlockUserSession import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockUserSession_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockUserSession

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockUserSession
    target = UserTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedLockUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockUserRight
    target = UserRightTarget()

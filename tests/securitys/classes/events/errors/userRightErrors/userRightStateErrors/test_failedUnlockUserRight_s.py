"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedUnlockUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockUserRight
    target = UserRightTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedLockUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockUserRight
    target = UserRightTarget()

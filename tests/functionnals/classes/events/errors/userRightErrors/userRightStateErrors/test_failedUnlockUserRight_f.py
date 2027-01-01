"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedUnlockUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockUserRight
    target = UserRightTarget()

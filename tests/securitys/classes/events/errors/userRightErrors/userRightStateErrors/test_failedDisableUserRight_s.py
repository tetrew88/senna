"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedDisableUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableUserRight
    target = UserRightTarget()

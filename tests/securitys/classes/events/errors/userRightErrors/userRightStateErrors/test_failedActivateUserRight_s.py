"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedActivateUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateUserRight
    target = UserRightTarget()

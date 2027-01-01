"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedDisableUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableUserRight
    target = UserRightTarget()

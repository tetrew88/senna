"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedActivateUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateUserRight
    target = UserRightTarget()

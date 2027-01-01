"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedChangeUserRightState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserRightState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserRightState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserRightState
    target = UserRightTarget()

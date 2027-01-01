"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedChangeUserRightState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserRightState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserRightState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserRightState
    target = UserRightTarget()

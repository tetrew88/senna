"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedResetUserRightTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetUserRightTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetUserRightTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetUserRightTimeToLive
    target = UserRightTarget()

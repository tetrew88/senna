"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedResetUserRightTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetUserRightTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetUserRightTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetUserRightTimeToLive
    target = UserRightTarget()

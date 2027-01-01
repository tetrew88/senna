"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedUpdateUserRightTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserRightTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserRightTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserRightTimeToLive
    target = UserRightTarget()

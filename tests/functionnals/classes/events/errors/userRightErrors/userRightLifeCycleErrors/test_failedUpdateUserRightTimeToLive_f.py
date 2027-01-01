"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedUpdateUserRightTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserRightTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserRightTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserRightTimeToLive
    target = UserRightTarget()

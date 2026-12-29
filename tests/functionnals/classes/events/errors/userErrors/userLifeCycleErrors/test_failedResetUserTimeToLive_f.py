"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedResetUserTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetUserTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetUserTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetUserTimeToLive
    target = UserTarget()

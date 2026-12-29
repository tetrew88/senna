"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedResetUserTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetUserTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetUserTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetUserTimeToLive
    target = UserTarget()

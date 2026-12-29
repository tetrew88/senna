"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedUpdateUserTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserTimeToLive
    target = UserTarget()

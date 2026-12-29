"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedUpdateUserTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserTimeToLive
    target = UserTarget()

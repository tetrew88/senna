"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedResetSystemTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetSystemTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetSystemTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetSystemTimeToLive
    target = SystemTarget()

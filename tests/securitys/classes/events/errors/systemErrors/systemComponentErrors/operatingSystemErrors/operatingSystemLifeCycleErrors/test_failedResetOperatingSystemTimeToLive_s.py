"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedResetOperatingSystemTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetOperatingSystemTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetOperatingSystemTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetOperatingSystemTimeToLive
    target = OperatingSystemTarget()

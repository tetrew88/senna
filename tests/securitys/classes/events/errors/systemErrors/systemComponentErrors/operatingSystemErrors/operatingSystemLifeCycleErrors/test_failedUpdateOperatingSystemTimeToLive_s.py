"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystemTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateOperatingSystemTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateOperatingSystemTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateOperatingSystemTimeToLive
    target = OperatingSystemTarget()

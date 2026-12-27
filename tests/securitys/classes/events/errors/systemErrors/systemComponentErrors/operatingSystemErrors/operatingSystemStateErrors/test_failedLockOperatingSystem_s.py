"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedLockOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockOperatingSystem
    target = OperatingSystemTarget()

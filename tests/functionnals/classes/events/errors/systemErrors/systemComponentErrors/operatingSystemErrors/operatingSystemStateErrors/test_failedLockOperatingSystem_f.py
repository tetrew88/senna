"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedLockOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockOperatingSystem
    target = OperatingSystemTarget()

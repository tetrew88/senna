"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedUnlockOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockOperatingSystem
    target = OperatingSystemTarget()

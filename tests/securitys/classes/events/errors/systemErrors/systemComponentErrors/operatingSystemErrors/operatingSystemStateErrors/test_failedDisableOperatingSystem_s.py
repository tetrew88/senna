"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedDisableOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableOperatingSystem
    target = OperatingSystemTarget()

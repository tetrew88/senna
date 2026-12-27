"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedActivateOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateOperatingSystem
    target = OperatingSystemTarget()

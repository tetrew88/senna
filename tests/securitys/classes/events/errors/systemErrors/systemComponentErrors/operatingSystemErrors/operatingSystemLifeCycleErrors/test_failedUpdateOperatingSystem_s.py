"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateOperatingSystem
    target = OperatingSystemTarget()

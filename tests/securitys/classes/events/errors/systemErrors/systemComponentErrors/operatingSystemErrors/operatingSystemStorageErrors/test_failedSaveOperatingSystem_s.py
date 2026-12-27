"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedSaveOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveOperatingSystem
    target = OperatingSystemTarget()

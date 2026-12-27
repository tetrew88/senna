"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedLoadOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadOperatingSystem
    target = OperatingSystemTarget()

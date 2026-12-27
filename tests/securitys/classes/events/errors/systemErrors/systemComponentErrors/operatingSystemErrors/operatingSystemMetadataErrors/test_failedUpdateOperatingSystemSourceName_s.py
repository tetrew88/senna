"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateOperatingSystemSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateOperatingSystemSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateOperatingSystemSourceName
    target = OperatingSystemTarget()

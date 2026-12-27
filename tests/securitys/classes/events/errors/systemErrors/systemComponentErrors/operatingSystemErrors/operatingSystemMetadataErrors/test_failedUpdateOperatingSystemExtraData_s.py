"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateOperatingSystemExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateOperatingSystemExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateOperatingSystemExtraData
    target = OperatingSystemTarget()

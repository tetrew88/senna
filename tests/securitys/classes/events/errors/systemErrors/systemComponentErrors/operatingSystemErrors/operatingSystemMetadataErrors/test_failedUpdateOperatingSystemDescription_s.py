"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateOperatingSystemDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateOperatingSystemDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateOperatingSystemDescription
    target = OperatingSystemTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateOperatingSystemDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateOperatingSystemDescription
    target = OperatingSystemTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateOperatingSystemExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateOperatingSystemExtraData
    target = OperatingSystemTarget()

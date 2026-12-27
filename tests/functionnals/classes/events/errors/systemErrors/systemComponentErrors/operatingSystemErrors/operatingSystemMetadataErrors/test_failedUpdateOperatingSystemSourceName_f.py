"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateOperatingSystemSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateOperatingSystemSourceName
    target = OperatingSystemTarget()

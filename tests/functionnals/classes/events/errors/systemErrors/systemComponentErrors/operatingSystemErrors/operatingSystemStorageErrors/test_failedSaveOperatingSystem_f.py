"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedSaveOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveOperatingSystem
    target = OperatingSystemTarget()

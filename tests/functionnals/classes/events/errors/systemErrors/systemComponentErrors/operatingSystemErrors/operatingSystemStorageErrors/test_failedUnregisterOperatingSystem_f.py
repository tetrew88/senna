"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedUnregisterOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterOperatingSystem
    target = OperatingSystemTarget()

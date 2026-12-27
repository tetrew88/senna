"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedLoadOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadOperatingSystem
    target = OperatingSystemTarget()

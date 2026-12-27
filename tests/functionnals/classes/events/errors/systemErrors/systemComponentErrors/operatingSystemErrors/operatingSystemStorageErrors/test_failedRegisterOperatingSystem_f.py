"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedRegisterOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterOperatingSystem
    target = OperatingSystemTarget()

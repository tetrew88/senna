"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedDisableOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableOperatingSystem
    target = OperatingSystemTarget()

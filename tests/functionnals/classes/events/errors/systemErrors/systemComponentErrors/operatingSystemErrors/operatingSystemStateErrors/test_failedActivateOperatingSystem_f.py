"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedActivateOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateOperatingSystem
    target = OperatingSystemTarget()

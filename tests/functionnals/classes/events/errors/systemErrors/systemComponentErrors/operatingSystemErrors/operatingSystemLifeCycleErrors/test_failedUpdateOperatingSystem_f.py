"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateOperatingSystem
    target = OperatingSystemTarget()

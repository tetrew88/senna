"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedInitializeOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeOperatingSystem
    target = OperatingSystemTarget()

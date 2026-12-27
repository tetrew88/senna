"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCreateOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateOperatingSystem
    target = OperatingSystemTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedRefreshOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshOperatingSystem
    target = OperatingSystemTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedRefreshOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefreshOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefreshOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefreshOperatingSystem
    target = OperatingSystemTarget()

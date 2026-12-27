"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCreateOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateOperatingSystem
    target = OperatingSystemTarget()

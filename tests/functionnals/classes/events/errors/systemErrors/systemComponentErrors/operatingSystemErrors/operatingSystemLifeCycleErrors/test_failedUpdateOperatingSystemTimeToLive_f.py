"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystemTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateOperatingSystemTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateOperatingSystemTimeToLive
    target = OperatingSystemTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedResetOperatingSystemTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetOperatingSystemTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetOperatingSystemTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetOperatingSystemTimeToLive
    target = OperatingSystemTarget()

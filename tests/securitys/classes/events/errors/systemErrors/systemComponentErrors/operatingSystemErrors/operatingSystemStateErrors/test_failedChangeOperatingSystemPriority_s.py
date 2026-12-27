"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeOperatingSystemPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeOperatingSystemPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeOperatingSystemPriority
    target = OperatingSystemTarget()

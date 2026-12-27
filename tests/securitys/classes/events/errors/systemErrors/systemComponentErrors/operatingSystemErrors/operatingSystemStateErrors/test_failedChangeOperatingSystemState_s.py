"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeOperatingSystemState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeOperatingSystemState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeOperatingSystemState
    target = OperatingSystemTarget()

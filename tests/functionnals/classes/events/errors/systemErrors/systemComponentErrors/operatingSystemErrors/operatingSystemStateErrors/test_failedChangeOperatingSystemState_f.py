"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeOperatingSystemState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeOperatingSystemState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeOperatingSystemState
    target = OperatingSystemTarget()

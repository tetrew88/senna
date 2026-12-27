"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.failedCheckMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMonitorChecksum
    target = MonitorTarget()

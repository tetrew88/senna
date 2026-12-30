"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.invalidHomeAutomationDeviceMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidHomeAutomationDeviceMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidHomeAutomationDeviceMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidHomeAutomationDeviceMonitorChecksum
    target = HomeAutomationDeviceMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.invalidHomeAutomationDeviceMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidHomeAutomationDeviceMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidHomeAutomationDeviceMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidHomeAutomationDeviceMonitorChecksum
    target = HomeAutomationDeviceMonitorTarget()

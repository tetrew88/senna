"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.homeAutomationDeviceMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorAccessError
    target = HomeAutomationDeviceMonitorTarget()

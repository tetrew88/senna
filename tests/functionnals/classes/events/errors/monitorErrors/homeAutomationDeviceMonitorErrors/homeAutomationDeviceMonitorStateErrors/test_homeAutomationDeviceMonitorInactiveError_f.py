"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorInactiveError
    target = HomeAutomationDeviceMonitorTarget()

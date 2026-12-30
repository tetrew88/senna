"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorLockedError
    target = HomeAutomationDeviceMonitorTarget()

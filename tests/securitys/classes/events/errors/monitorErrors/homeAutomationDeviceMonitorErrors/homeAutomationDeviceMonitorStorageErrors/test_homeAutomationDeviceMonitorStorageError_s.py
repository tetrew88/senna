"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.homeAutomationDeviceMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorStorageError
    target = HomeAutomationDeviceMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.homeAutomationDeviceMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorStorageError
    target = HomeAutomationDeviceMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorSerializationErrors.homeAutomationDeviceMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorSerializationError
    target = HomeAutomationDeviceMonitorTarget()

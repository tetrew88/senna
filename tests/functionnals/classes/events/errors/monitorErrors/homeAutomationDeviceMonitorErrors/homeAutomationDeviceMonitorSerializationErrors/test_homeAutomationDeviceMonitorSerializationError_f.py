"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorSerializationErrors.homeAutomationDeviceMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorSerializationError
    target = HomeAutomationDeviceMonitorTarget()

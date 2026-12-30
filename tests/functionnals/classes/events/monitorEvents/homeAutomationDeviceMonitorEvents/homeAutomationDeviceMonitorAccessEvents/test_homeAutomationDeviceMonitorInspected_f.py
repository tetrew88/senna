"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorAccessEvents.homeAutomationDeviceMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorInspected
    target = HomeAutomationDeviceMonitorTarget()

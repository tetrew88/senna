"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorStopped
    target = HomeAutomationDeviceMonitorTarget()

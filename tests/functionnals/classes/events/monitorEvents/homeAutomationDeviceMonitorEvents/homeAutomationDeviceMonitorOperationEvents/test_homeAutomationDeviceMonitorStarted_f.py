"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorStarted
    target = HomeAutomationDeviceMonitorTarget()

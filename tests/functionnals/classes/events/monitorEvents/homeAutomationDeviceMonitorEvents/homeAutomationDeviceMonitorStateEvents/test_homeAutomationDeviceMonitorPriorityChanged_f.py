"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorPriorityChanged
    target = HomeAutomationDeviceMonitorTarget()

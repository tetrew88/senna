"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorStateChanged
    target = HomeAutomationDeviceMonitorTarget()

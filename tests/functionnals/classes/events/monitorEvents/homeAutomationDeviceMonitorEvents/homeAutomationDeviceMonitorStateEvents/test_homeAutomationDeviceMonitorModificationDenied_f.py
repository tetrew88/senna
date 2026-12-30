"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorModificationDenied
    target = HomeAutomationDeviceMonitorTarget()

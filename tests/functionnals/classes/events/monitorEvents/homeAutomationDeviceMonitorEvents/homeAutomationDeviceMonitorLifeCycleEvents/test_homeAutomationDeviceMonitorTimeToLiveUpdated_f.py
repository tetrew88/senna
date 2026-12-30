"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorTimeToLiveUpdated
    target = HomeAutomationDeviceMonitorTarget()

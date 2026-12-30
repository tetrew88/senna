"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorTimeToLiveResetted
    target = HomeAutomationDeviceMonitorTarget()

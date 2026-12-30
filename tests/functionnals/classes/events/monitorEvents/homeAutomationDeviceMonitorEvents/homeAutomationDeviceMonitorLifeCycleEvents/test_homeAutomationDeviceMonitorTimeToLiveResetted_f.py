"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorTimeToLiveResetted
    target = HomeAutomationDeviceMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.homeAutomationDeviceMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorLifeCycleError
    target = HomeAutomationDeviceMonitorTarget()

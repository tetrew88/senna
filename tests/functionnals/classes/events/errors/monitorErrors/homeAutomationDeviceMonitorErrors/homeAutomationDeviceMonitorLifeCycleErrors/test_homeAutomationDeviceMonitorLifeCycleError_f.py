"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.homeAutomationDeviceMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorLifeCycleError
    target = HomeAutomationDeviceMonitorTarget()

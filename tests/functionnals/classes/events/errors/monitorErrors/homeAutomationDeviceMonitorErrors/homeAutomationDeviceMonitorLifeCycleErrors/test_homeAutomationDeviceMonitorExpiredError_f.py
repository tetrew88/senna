"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.homeAutomationDeviceMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorExpiredError
    target = HomeAutomationDeviceMonitorTarget()

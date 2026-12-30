"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorUnlockedError
    target = HomeAutomationDeviceMonitorTarget()

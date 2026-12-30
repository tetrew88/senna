"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorLockedError
    target = HomeAutomationDeviceMonitorTarget()

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedChangeHomeAutomationDeviceMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHomeAutomationDeviceMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHomeAutomationDeviceMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHomeAutomationDeviceMonitorState
    target = HomeAutomationDeviceMonitorTarget()

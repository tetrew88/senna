"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedChangeHomeAutomationDeviceMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHomeAutomationDeviceMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHomeAutomationDeviceMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHomeAutomationDeviceMonitorState
    target = HomeAutomationDeviceMonitorTarget()

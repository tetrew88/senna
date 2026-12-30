"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedCheckHomeAutomationDevices import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationDevices_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDevices

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationDevices
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, HomeAutomationDeviceMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "homeAutomationDeviceMonitorOperationError",
        "event": "failed check home automation devices",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation devices error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation devices error"
    }

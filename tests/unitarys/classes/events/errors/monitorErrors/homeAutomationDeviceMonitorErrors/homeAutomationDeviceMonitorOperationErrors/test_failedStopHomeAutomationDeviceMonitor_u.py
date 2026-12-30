"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedStopHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedStopMonitor, HomeAutomationDeviceMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "homeAutomationDeviceMonitorOperationError",
        "event": "failed stop home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop home automation device monitor error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedStartHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedStartMonitor, HomeAutomationDeviceMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "homeAutomationDeviceMonitorOperationError",
        "event": "failed start home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start home automation device monitor error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.homeAutomationDeviceMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorOperationError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorOperationError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "homeAutomationDeviceMonitorOperationError",
        "event": "home automation device monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor operation error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor operation error"
    }

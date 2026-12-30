"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorStateError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorStateError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "home automation device monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor state error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor state error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorInactiveError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorInactiveError, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "home automation device monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor inactive error"
    }

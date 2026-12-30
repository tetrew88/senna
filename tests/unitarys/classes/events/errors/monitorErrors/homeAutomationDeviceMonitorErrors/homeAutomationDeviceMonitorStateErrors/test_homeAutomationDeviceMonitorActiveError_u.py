"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorActiveError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorActiveError, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "home automation device monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device monitor active error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor active error"
    }

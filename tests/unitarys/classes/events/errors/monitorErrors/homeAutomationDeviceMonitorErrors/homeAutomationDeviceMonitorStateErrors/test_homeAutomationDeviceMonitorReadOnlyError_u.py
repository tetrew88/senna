"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorReadOnlyError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorReadOnlyError, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "home automation device monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device monitor read only error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor read only error"
    }

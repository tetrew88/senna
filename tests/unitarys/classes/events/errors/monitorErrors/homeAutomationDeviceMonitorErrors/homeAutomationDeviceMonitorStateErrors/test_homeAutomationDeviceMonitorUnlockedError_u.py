"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorUnlockedError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorUnlockedError, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "home automation device monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation device monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor unlocked error"
    }

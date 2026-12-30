"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorLockedError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorLockedError, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "home automation device monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of home automation device monitor locked error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor locked error"
    }

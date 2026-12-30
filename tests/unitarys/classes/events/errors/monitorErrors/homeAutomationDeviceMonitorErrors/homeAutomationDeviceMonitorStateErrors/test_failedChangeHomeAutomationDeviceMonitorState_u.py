"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedChangeHomeAutomationDeviceMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHomeAutomationDeviceMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHomeAutomationDeviceMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHomeAutomationDeviceMonitorState
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedChangeMonitorState, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "failed change home automation device monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change home automation device monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change home automation device monitor state error"
    }

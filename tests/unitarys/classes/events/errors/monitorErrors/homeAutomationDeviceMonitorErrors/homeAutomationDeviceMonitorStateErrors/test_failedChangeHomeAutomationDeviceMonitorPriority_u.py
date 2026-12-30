"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedChangeHomeAutomationDeviceMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHomeAutomationDeviceMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHomeAutomationDeviceMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHomeAutomationDeviceMonitorPriority
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedChangeMonitorPriority, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "failed change home automation device monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change home automation device monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change home automation device monitor priority error"
    }

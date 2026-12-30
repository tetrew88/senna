"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedActivateHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedActivateMonitor, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "failed activate home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate home automation device monitor error"
    }

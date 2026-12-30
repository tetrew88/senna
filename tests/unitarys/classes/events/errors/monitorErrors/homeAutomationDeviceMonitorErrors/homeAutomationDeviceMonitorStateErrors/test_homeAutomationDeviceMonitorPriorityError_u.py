"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.homeAutomationDeviceMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorPriorityError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorPriorityError, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "home automation device monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device monitor priority error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor priority error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorModificationDenied
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorModificationDenied, HomeAutomationDeviceMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of home automation device monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor modification denied event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorStateChanged
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorStateChanged, HomeAutomationDeviceMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor state changed event"
    }

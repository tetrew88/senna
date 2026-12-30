"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorStateEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorStateEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceMonitorStateEvent",
        "event": "home automation device monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor state event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor state event"
    }

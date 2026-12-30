"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorOperationEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorOperationEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "homeAutomationDeviceMonitorOperationEvent",
        "event": "home automation device monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor operation event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor operation event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorStarted
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorStarted, HomeAutomationDeviceMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "homeAutomationDeviceMonitorOperationEvent",
        "event": "home automation device monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor started event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor started event"
    }

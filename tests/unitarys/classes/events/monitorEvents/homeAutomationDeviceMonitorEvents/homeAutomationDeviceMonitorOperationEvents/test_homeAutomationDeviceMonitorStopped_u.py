"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorStopped
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorStopped, HomeAutomationDeviceMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "homeAutomationDeviceMonitorOperationEvent",
        "event": "home automation device monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor stopped event"
    }

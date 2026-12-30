"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorEvent",
        "event": "home automation device monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor event",
        "classDescription": "class contained all basic information/functinality of all home automation device monitor event of the core"
    }

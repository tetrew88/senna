"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorAccessEvents.homeAutomationDeviceMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorAccessEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorAccessEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceMonitorAccessEvent",
        "event": "home automation device monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor access event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor access event"
    }

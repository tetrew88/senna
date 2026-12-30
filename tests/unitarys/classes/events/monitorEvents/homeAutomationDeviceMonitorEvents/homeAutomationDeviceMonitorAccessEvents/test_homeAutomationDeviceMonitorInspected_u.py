"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorAccessEvents.homeAutomationDeviceMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorInspected
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorInspected, HomeAutomationDeviceMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "homeAutomationDeviceMonitorAccessEvent",
        "event": "home automation device monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor inspected event"
    }

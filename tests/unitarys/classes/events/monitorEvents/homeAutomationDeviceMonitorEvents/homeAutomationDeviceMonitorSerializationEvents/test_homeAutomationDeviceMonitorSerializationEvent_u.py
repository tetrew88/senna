"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorSerializationEvents.homeAutomationDeviceMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorSerializationEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorSerializationEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceMonitorSerializationEvent",
        "event": "home automation device monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor serialization event"
    }

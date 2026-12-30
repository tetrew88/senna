"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorSerializationEvents.homeAutomationDeviceMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorDeserialized
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorDeserialized, HomeAutomationDeviceMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceMonitorSerializationEvent",
        "event": "home automation device monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor deserialized event"
    }

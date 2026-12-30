"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorSerializationEvents.homeAutomationDeviceMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorSerialized
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorSerialized, HomeAutomationDeviceMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceMonitorSerializationEvent",
        "event": "home automation device monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor serialized event"
    }

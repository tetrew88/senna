"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorDeserialized
    target = SystemMonitorTarget()
    mothers = (MonitorDeserialized, SystemMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemMonitorSerializationEvent",
        "event": "system monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a system monitor deserialized event"
    }

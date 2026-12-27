"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorSerializationEvent
    target = SystemMonitorTarget()
    mothers = (MonitorSerializationEvent, SystemMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemMonitorSerializationEvent",
        "event": "system monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a system monitor serialization event"
    }

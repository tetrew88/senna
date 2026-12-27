"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorSerialized
    target = SystemMonitorTarget()
    mothers = (MonitorSerialized, SystemMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemMonitorSerializationEvent",
        "event": "system monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a system monitor serialized event"
    }

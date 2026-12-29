"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorSerializationEvent
    target = ModMonitorTarget()
    mothers = (MonitorSerializationEvent, ModMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modMonitorSerializationEvent",
        "event": "mod monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a mod monitor serialization event"
    }

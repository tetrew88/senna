"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorSerializationEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorSerializationEvent, ProtocolMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolMonitorSerializationEvent",
        "event": "protocol monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor serialization event"
    }

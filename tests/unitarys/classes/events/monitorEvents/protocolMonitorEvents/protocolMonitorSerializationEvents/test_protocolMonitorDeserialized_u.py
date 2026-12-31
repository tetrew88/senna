"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorDeserialized
    target = ProtocolMonitorTarget()
    mothers = (MonitorDeserialized, ProtocolMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolMonitorSerializationEvent",
        "event": "protocol monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor deserialized event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorSerialized
    target = ProtocolMonitorTarget()
    mothers = (MonitorSerialized, ProtocolMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolMonitorSerializationEvent",
        "event": "protocol monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor serialized event"
    }

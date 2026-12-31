"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeserialized
    target = ProtocolTarget()
    mothers = (ProtocolSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolSerializationEvent",
        "event": "protocol deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol deserialized event",
        "classDescription": "class contained all basic information/functinality of a protocol deserialized event"
    }
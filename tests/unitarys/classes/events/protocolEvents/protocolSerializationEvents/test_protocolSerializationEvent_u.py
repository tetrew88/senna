"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolSerializationEvent
    target = ProtocolTarget()
    mothers = (ClassSerializationEvent, ProtocolEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolSerializationEvent",
        "event": "protocol serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol serialization event",
        "classDescription": "class contained all basic information/functinality of a protocol serialization event"
    }
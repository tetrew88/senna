"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolSerialized
    target = ProtocolTarget()
    mothers = (ProtocolSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolSerializationEvent",
        "event": "protocol serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol serialized event",
        "classDescription": "class contained all basic information/functinality of a protocol serialized event"
    }
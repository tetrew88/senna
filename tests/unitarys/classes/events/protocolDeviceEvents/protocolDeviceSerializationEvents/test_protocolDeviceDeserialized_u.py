"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceDeserialized
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolDeviceSerializationEvent",
        "event": "protocol device deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device deserialized event",
        "classDescription": "class contained all basic information/functinality of a protocol device deserialized event"
    }
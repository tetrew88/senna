"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceSerializationEvent
    target = ProtocolDeviceTarget()
    mothers = (ClassSerializationEvent, ProtocolDeviceEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolDeviceSerializationEvent",
        "event": "protocol device serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device serialization event",
        "classDescription": "class contained all basic information/functinality of a protocol device serialization event"
    }
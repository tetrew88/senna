"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceSerialized
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolDeviceSerializationEvent",
        "event": "protocol device serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device serialized event",
        "classDescription": "class contained all basic information/functinality of a protocol device serialized event"
    }
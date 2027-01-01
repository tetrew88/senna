"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingSerializationEvent
    target = HostPairingTarget()
    mothers = (ClassSerializationEvent, HostPairingEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostPairingSerializationEvent",
        "event": "host pairing serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing serialization event",
        "classDescription": "class contained all basic information/functinality of a host pairing serialization event"
    }

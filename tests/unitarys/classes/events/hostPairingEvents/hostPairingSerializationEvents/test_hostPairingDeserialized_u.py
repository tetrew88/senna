"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingDeserialized
    target = HostPairingTarget()
    mothers = (HostPairingSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostPairingSerializationEvent",
        "event": "host pairing deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing deserialized event",
        "classDescription": "class contained all basic information/functinality of a host pairing deserialized event"
    }

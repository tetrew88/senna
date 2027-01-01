"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingSerialized
    target = HostPairingTarget()
    mothers = (HostPairingSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostPairingSerializationEvent",
        "event": "host pairing serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing serialized event",
        "classDescription": "class contained all basic information/functinality of a host pairing serialized event"
    }

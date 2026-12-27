"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerDeserialized
    target = NetworkServerTarget()
    mothers = (NetworkServerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkServerSerializationEvent",
        "event": "network server deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server deserialized event",
        "classDescription": "class contained all basic information/functinality of a network server deserialized event"
    }

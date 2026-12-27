"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerSerializationEvent
    target = NetworkServerTarget()
    mothers = (ClassSerializationEvent, NetworkServerEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkServerSerializationEvent",
        "event": "network server serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server serialization event",
        "classDescription": "class contained all basic information/functinality of a network server serialization event"
    }

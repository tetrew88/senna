"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerSerialized
    target = NetworkServerTarget()
    mothers = (NetworkServerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkServerSerializationEvent",
        "event": "network server serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server serialized event",
        "classDescription": "class contained all basic information/functinality of a network server serialized event"
    }

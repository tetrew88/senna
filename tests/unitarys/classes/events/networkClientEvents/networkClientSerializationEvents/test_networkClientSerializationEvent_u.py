"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientSerializationEvent
    target = NetworkClientTarget()
    mothers = (ClassSerializationEvent, NetworkClientEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkClientSerializationEvent",
        "event": "network client serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client serialization event",
        "classDescription": "class contained all basic information/functinality of a network client serialization event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientDeserialized
    target = NetworkClientTarget()
    mothers = (NetworkClientSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkClientSerializationEvent",
        "event": "network client deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client deserialized event",
        "classDescription": "class contained all basic information/functinality of a network client deserialized event"
    }

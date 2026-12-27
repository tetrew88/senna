"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientSerialized
    target = NetworkClientTarget()
    mothers = (NetworkClientSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "networkClientSerializationEvent",
        "event": "network client serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client serialized event",
        "classDescription": "class contained all basic information/functinality of a network client serialized event"
    }

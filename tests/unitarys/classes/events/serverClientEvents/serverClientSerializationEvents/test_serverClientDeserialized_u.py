"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientDeserialized
    target = ServerClientTarget()
    mothers = (ServerClientSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "serverClientSerializationEvent",
        "event": "server client deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client deserialized event",
        "classDescription": "class contained all basic information/functinality of a server client deserialized event"
    }

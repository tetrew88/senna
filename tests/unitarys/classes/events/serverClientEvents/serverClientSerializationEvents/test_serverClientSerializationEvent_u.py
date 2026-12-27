"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientSerializationEvent
    target = ServerClientTarget()
    mothers = (ClassSerializationEvent, ServerClientEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "serverClientSerializationEvent",
        "event": "server client serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client serialization event",
        "classDescription": "class contained all basic information/functinality of a server client serialization event"
    }

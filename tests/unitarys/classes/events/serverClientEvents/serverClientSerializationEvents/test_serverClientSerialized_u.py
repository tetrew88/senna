"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientSerialized
    target = ServerClientTarget()
    mothers = (ServerClientSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "serverClientSerializationEvent",
        "event": "server client serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client serialized event",
        "classDescription": "class contained all basic information/functinality of a server client serialized event"
    }

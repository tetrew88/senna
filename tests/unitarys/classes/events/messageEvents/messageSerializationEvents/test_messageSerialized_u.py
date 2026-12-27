"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageSerialized
    target = MessageTarget()
    mothers = (MessageSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "messageSerializationEvent",
        "event": "message serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message serialized event",
        "classDescription": "class contained all basic information/functinality of a message serialized event"
    }

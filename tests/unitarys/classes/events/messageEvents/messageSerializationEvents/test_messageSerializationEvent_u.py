"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageSerializationEvent
    target = MessageTarget()
    mothers = (ClassSerializationEvent, MessageEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "messageSerializationEvent",
        "event": "message serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message serialization event",
        "classDescription": "class contained all basic information/functinality of a message serialization event"
    }

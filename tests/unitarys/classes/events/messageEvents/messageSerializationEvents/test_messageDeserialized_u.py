"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageSerializationEvents.messageDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageDeserialized
    target = MessageTarget()
    mothers = (MessageSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "messageSerializationEvent",
        "event": "message deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message deserialized event",
        "classDescription": "class contained all basic information/functinality of a message deserialized event"
    }

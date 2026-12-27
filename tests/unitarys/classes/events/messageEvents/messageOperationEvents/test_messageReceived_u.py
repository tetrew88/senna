"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageReceived import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageReceived_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageReceived

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageReceived
    target = MessageTarget()
    mothers = (MessageOperationEvent,)
    defaultValues = {
        "messageAction": "receive",
        "eventType": "messageOperationEvent",
        "event": "message received",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message received event",
        "classDescription": "class contained all basic information/functinality of a message received event"
    }

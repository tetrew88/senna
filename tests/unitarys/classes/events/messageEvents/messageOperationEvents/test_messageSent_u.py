"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageSent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageSent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageSent
    target = MessageTarget()
    mothers = (MessageOperationEvent,)
    defaultValues = {
        "messageAction": "send",
        "eventType": "messageOperationEvent",
        "event": "message sent",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message sent event",
        "classDescription": "class contained all basic information/functinality of a message sent event"
    }

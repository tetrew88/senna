"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSigned import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageSigned_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageSigned

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageSigned
    target = MessageTarget()
    mothers = (MessageOperationEvent,)
    defaultValues = {
        "messageAction": "sign",
        "eventType": "messageOperationEvent",
        "event": "message signed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message signed event",
        "classDescription": "class contained all basic information/functinality of a message signed event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageSignatureVerified import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageSignatureVerified_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageSignatureVerified

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageSignatureVerified
    target = MessageTarget()
    mothers = (MessageOperationEvent,)
    defaultValues = {
        "messageAction": "verify",
        "eventType": "messageOperationEvent",
        "event": "message signature verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message signature verified event",
        "classDescription": "class contained all basic information/functinality of a message signature verified event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageOperationEvents.messageOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageOperationEvent
    target = MessageTarget()
    mothers = (MessageEvent,)
    defaultValues = {
        "messageAction": "",
        "eventType": "messageOperationEvent",
        "event": "message operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message operation event",
        "classDescription": "class contained all basic information/functinality of all message operation event of the core"
    }

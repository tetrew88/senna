"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageStateEvent
    target = MessageTarget()
    mothers = (ClassStateEvent, MessageEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "messageStateEvent",
        "event": "message state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message state event",
        "classDescription": "class contained all basic information/functinality of a message state event"
    }

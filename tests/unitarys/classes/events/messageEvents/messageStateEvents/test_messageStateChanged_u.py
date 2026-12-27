"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageStateChanged
    target = MessageTarget()
    mothers = (MessageStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "messageStateEvent",
        "event": "message state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message state changed event",
        "classDescription": "class contained all basic information/functinality of a message state changed event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messagePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_messagePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessagePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessagePriorityChanged
    target = MessageTarget()
    mothers = (MessageStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "messageStateEvent",
        "event": "message priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message priority changed event",
        "classDescription": "class contained all basic information/functinality of a message priority changed event"
    }

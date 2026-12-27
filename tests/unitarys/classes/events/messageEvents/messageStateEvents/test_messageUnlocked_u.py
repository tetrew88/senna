"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageUnlocked
    target = MessageTarget()
    mothers = (MessageStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "messageStateEvent",
        "event": "message unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message unlocked event",
        "classDescription": "class contained all basic information/functinality of a message unlocked event"
    }

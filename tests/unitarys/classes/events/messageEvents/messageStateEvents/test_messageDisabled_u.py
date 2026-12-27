"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageDisabled
    target = MessageTarget()
    mothers = (MessageStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "messageStateEvent",
        "event": "message disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message disabled event",
        "classDescription": "class contained all basic information/functinality of a message disabled event"
    }

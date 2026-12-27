"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageModificationDenied
    target = MessageTarget()
    mothers = (MessageStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "messageStateEvent",
        "event": "message modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of message modification denied event",
        "classDescription": "class contained all basic information/functinality of a message modification denied event"
    }

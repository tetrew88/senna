"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageActivated
    target = MessageTarget()
    mothers = (MessageStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "messageStateEvent",
        "event": "message activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message activated event",
        "classDescription": "class contained all basic information/functinality of a message activated event"
    }

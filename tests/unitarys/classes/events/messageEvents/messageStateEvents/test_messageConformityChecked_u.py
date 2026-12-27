"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageConformityChecked
    target = MessageTarget()
    mothers = (MessageStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "messageStateEvent",
        "event": "message conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message conformity checked event",
        "classDescription": "class contained all basic information/functinality of a message conformity checked event"
    }

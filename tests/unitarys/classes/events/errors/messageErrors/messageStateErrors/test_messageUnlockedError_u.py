"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageUnlockedError
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "messageStateError",
        "event": "message unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of message unlocked error",
        "classDescription": "class contained all basic information/functinality of a message unlocked error"
    }

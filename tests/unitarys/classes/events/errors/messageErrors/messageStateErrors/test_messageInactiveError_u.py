"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageInactiveError
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "messageStateError",
        "event": "message inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of message inactive error",
        "classDescription": "class contained all basic information/functinality of a message inactive error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messagePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messagePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessagePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessagePriorityError
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "messageStateError",
        "event": "message priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of message priority error",
        "classDescription": "class contained all basic information/functinality of a message priority error"
    }

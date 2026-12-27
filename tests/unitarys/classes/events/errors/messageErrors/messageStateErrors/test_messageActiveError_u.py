"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageActiveError
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "messageStateError",
        "event": "message active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of message active error",
        "classDescription": "class contained all basic information/functinality of a message active error"
    }

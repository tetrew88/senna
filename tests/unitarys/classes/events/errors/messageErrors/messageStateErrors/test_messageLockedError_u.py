"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageLockedError
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "messageStateError",
        "event": "message locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of message locked error",
        "classDescription": "class contained all basic information/functinality of a message locked error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageStateError
    target = MessageTarget()
    mothers = (ClassStateError, MessageError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "messageStateError",
        "event": "message state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message state error",
        "classDescription": "class contained all basic information/functinality of all message state error of the core"
    }

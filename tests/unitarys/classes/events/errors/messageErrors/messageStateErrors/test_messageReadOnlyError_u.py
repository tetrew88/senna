"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageReadOnlyError
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "messageStateError",
        "event": "message read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of message read only error",
        "classDescription": "class contained all basic information/functinality of a message read only error"
    }

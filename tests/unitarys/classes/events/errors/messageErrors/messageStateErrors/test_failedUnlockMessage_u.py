"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedUnlockMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockMessage
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "messageStateError",
        "event": "failed unlock message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock message error",
        "classDescription": "class contained all basic information/functinality of a failed unlock message error"
    }

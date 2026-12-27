"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedLockMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockMessage
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "messageStateError",
        "event": "failed lock message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock message error",
        "classDescription": "class contained all basic information/functinality of a failed lock message error"
    }

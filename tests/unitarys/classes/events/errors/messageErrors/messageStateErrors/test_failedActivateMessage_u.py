"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedActivateMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateMessage
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "messageStateError",
        "event": "failed activate message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate message error",
        "classDescription": "class contained all basic information/functinality of a failed activate message error"
    }

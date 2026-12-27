"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedDisableMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableMessage
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "messageStateError",
        "event": "failed disable message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable message error",
        "classDescription": "class contained all basic information/functinality of a failed disable message error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedChangeMessagePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeMessagePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeMessagePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeMessagePriority
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "messageStateError",
        "event": "failed change message priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change message priority error",
        "classDescription": "class contained all basic information/functinality of a failed change message priority error"
    }

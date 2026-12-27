"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedChangeMessageState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeMessageState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeMessageState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeMessageState
    target = MessageTarget()
    mothers = (MessageStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "messageStateError",
        "event": "failed change message state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change message state error",
        "classDescription": "class contained all basic information/functinality of a failed change message state error"
    }

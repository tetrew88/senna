"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedChangeProtocolState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProtocolState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProtocolState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProtocolState
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolStateError",
        "event": "failed change protocol state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change protocol state error",
        "classDescription": "class contained all basic information/functinality of a failed change protocol state error"
    }
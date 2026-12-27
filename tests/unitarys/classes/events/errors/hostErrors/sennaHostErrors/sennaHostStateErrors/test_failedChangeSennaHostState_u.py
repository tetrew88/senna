"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedChangeSennaHostState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSennaHostState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSennaHostState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSennaHostState
    target = SennaHostTarget()
    mothers = (FailedChangeHostState, SennaHostStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateError",
        "event": "failed change senna host state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change senna host state error",
        "classDescription": "class contained all basic information/functinality of a failed change senna host state error"
    }

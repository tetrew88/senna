"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedChangeSennaProcessState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSennaProcessState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSennaProcessState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSennaProcessState
    target = SennaProcessTarget()
    mothers = (FailedChangeProcessState, SennaProcessStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "sennaProcessStateError",
        "event": "failed change senna process state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change senna process state error",
        "classDescription": "class contained all basic information/functinality of a failed change senna process state error"
    }

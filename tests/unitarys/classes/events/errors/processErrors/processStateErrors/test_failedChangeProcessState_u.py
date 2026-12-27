"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedChangeProcessState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProcessState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProcessState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProcessState
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processStateError",
        "event": "failed change process state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change process state error",
        "classDescription": "class contained all basic information/functinality of a failed change process state error"
    }

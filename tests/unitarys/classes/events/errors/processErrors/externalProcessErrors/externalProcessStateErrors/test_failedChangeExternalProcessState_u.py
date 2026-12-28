"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedChangeExternalProcessState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExternalProcessState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExternalProcessState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExternalProcessState
    target = ExternalProcessTarget()
    mothers = (FailedChangeProcessState, ExternalProcessStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "externalProcessStateError",
        "event": "failed change external process state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change external process state error",
        "classDescription": "class contained all basic information/functinality of a failed change external process state error"
    }

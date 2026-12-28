"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedUnlockSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedUnlockProcess, SennaProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaProcessStateError",
        "event": "failed unlock senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock senna process error",
        "classDescription": "class contained all basic information/functinality of a failed unlock senna process error"
    }

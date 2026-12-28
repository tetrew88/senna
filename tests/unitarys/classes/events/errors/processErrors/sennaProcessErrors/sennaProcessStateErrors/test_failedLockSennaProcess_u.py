"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedLockSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedLockProcess, SennaProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaProcessStateError",
        "event": "failed lock senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock senna process error",
        "classDescription": "class contained all basic information/functinality of a failed lock senna process error"
    }

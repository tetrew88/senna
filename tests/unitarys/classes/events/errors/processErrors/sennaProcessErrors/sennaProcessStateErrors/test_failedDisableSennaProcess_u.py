"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedDisableSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedDisableProcess, SennaProcessStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaProcessStateError",
        "event": "failed disable senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable senna process error",
        "classDescription": "class contained all basic information/functinality of a failed disable senna process error"
    }

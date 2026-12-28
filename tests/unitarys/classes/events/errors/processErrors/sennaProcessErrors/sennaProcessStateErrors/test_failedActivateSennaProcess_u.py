"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedActivateSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedActivateProcess, SennaProcessStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaProcessStateError",
        "event": "failed activate senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate senna process error",
        "classDescription": "class contained all basic information/functinality of a failed activate senna process error"
    }

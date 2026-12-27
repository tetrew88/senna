"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedUnlockProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProcess
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processStateError",
        "event": "failed unlock process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock process error",
        "classDescription": "class contained all basic information/functinality of a failed unlock process error"
    }

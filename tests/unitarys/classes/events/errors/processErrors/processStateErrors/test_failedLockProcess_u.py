"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedLockProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProcess
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processStateError",
        "event": "failed lock process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock process error",
        "classDescription": "class contained all basic information/functinality of a failed lock process error"
    }

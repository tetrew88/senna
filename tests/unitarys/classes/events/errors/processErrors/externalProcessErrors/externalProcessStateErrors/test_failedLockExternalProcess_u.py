"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedLockExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedLockProcess, ExternalProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalProcessStateError",
        "event": "failed lock external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock external process error",
        "classDescription": "class contained all basic information/functinality of a failed lock external process error"
    }

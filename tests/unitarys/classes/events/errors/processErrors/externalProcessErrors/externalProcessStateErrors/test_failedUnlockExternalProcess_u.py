"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedUnlockExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedUnlockProcess, ExternalProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalProcessStateError",
        "event": "failed unlock external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock external process error",
        "classDescription": "class contained all basic information/functinality of a failed unlock external process error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedDisableExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedDisableProcess, ExternalProcessStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalProcessStateError",
        "event": "failed disable external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable external process error",
        "classDescription": "class contained all basic information/functinality of a failed disable external process error"
    }

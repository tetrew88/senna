"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedActivateExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedActivateProcess, ExternalProcessStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalProcessStateError",
        "event": "failed activate external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate external process error",
        "classDescription": "class contained all basic information/functinality of a failed activate external process error"
    }

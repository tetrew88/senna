"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedKillExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedKillExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedKillExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedKillExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedKillProcess, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "kill",
        "eventType": "externalProcessOperationError",
        "event": "failed kill external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed kill external process error",
        "classDescription": "class contained all basic information/functinality of a failed kill external process error"
    }

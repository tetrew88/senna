"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedWaitExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWaitExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWaitExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWaitExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedWaitProcess, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "wait",
        "eventType": "externalProcessOperationError",
        "event": "failed wait external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed wait external process error",
        "classDescription": "class contained all basic information/functinality of a failed wait external process error"
    }

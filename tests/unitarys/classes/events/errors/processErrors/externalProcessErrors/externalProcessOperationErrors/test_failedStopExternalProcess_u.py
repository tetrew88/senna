"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedStopExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedStopProcess, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "stop",
        "eventType": "externalProcessOperationError",
        "event": "failed stop external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop external process error",
        "classDescription": "class contained all basic information/functinality of a failed stop external process error"
    }

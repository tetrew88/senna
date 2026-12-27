"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedStopProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopProcess
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "stop",
        "eventType": "processOperationError",
        "event": "failed stop process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop process error",
        "classDescription": "class contained all basic information/functinality of a failed stop process error"
    }

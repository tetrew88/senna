"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedStopSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedStopProcess, SennaProcessOperationError)
    defaultValues = {
        "processAction": "stop",
        "eventType": "sennaProcessOperationError",
        "event": "failed stop senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop senna process error",
        "classDescription": "class contained all basic information/functinality of a failed stop senna process error"
    }

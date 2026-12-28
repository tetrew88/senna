"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedStartSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedStartProcess, SennaProcessOperationError)
    defaultValues = {
        "processAction": "start",
        "eventType": "sennaProcessOperationError",
        "event": "failed start senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start senna process error",
        "classDescription": "class contained all basic information/functinality of a failed start senna process error"
    }

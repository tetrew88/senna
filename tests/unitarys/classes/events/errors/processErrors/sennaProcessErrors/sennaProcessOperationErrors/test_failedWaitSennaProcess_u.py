"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedWaitSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWaitSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWaitSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWaitSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedWaitProcess, SennaProcessOperationError)
    defaultValues = {
        "processAction": "wait",
        "eventType": "sennaProcessOperationError",
        "event": "failed wait senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed wait senna process error",
        "classDescription": "class contained all basic information/functinality of a failed wait senna process error"
    }

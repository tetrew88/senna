"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedRestartSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRestartSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRestartSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRestartSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedRestartProcess, SennaProcessOperationError)
    defaultValues = {
        "processAction": "restart",
        "eventType": "sennaProcessOperationError",
        "event": "failed restart senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed restart senna process error",
        "classDescription": "class contained all basic information/functinality of a failed restart senna process error"
    }

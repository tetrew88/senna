"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedSuspendSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSuspendSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSuspendSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSuspendSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedSuspendProcess, SennaProcessOperationError)
    defaultValues = {
        "processAction": "suspend",
        "eventType": "sennaProcessOperationError",
        "event": "failed suspend senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed suspend senna process error",
        "classDescription": "class contained all basic information/functinality of a failed suspend senna process error"
    }

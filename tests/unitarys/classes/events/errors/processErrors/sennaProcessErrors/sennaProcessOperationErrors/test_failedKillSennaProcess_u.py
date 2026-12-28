"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedKillSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedKillSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedKillSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedKillSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedKillProcess, SennaProcessOperationError)
    defaultValues = {
        "processAction": "kill",
        "eventType": "sennaProcessOperationError",
        "event": "failed kill senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed kill senna process error",
        "classDescription": "class contained all basic information/functinality of a failed kill senna process error"
    }

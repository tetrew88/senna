"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedInspectSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedInspectProcess, SennaProcessAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "sennaProcessAccessError",
        "event": "failed inspect senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect senna process error",
        "classDescription": "class contained all basic information/functinality of a failed inspect senna process error"
    }

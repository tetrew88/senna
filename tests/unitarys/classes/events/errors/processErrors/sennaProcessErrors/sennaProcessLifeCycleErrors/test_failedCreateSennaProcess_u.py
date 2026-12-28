"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedCreateSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedCreateProcess, SennaProcessLifeCycleError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "failed create senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create senna process error",
        "classDescription": "class contained all basic information/functinality of a failed create senna process error"
    }

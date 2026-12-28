"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedUpdateSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedUpdateProcess, SennaProcessLifeCycleError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "failed update senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna process error",
        "classDescription": "class contained all basic information/functinality of a failed update senna process error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.failedResumeSennaProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResumeSennaProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResumeSennaProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResumeSennaProcess
    target = SennaProcessTarget()
    mothers = (FailedResumeProcess, SennaProcessOperationError)
    defaultValues = {
        "processAction": "resume",
        "eventType": "sennaProcessOperationError",
        "event": "failed resume senna process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed resume senna process error",
        "classDescription": "class contained all basic information/functinality of a failed resume senna process error"
    }

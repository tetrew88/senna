"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedResumeProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResumeProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResumeProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResumeProcess
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "resume",
        "eventType": "processOperationError",
        "event": "failed resume process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed resume process error",
        "classDescription": "class contained all basic information/functinality of a failed resume process error"
    }

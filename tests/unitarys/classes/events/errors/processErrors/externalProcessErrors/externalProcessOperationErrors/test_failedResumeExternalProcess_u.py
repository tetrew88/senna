"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedResumeExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResumeExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResumeExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResumeExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedResumeProcess, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "resume",
        "eventType": "externalProcessOperationError",
        "event": "failed resume external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed resume external process error",
        "classDescription": "class contained all basic information/functinality of a failed resume external process error"
    }

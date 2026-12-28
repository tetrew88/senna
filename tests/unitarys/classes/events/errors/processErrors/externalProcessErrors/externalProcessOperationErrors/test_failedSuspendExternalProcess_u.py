"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedSuspendExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSuspendExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSuspendExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSuspendExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedSuspendProcess, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "suspend",
        "eventType": "externalProcessOperationError",
        "event": "failed suspend external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed suspend external process error",
        "classDescription": "class contained all basic information/functinality of a failed suspend external process error"
    }

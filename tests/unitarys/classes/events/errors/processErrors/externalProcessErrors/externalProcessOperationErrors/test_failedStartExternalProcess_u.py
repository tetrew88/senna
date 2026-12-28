"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedStartExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedStartProcess, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "start",
        "eventType": "externalProcessOperationError",
        "event": "failed start external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start external process error",
        "classDescription": "class contained all basic information/functinality of a failed start external process error"
    }

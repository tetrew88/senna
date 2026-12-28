"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedRestartExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRestartExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRestartExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRestartExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedRestartProcess, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "restart",
        "eventType": "externalProcessOperationError",
        "event": "failed restart external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed restart external process error",
        "classDescription": "class contained all basic information/functinality of a failed restart external process error"
    }

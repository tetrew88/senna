"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedSuspendProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSuspendProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSuspendProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSuspendProcess
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "suspend",
        "eventType": "processOperationError",
        "event": "failed suspend process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed suspend process error",
        "classDescription": "class contained all basic information/functinality of a failed suspend process error"
    }

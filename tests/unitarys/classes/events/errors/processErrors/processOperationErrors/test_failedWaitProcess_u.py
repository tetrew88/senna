"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedWaitProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWaitProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWaitProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWaitProcess
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "wait",
        "eventType": "processOperationError",
        "event": "failed wait process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed wait process error",
        "classDescription": "class contained all basic information/functinality of a failed wait process error"
    }

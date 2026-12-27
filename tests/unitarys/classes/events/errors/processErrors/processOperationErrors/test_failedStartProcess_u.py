"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedStartProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartProcess
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "start",
        "eventType": "processOperationError",
        "event": "failed start process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start process error",
        "classDescription": "class contained all basic information/functinality of a failed start process error"
    }

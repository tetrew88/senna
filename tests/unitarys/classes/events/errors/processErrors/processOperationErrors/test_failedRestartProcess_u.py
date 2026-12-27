"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedRestartProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRestartProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRestartProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRestartProcess
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "restart",
        "eventType": "processOperationError",
        "event": "failed restart process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed restart process error",
        "classDescription": "class contained all basic information/functinality of a failed restart process error"
    }

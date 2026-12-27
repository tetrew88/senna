"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedKillProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedKillProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedKillProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedKillProcess
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "kill",
        "eventType": "processOperationError",
        "event": "failed kill process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed kill process error",
        "classDescription": "class contained all basic information/functinality of a failed kill process error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processRestartLimitReached import *
from tests.commons.commonTargetEventTests_u import *

class Test_processRestartLimitReached_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessRestartLimitReached

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessRestartLimitReached
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "restartCount": 0,
        "restartPeriod": 0.0,
        "processAction": "restart",
        "eventType": "processOperationError",
        "event": "process restart limit reached",
        "eventCode": 500,
        "eventLevel": 3,
        "description": "instance of process restart limit reached error",
        "classDescription": "class contained all basic information/functinality of a process restart limit reached error"
    }

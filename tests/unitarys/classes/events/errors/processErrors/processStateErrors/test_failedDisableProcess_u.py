"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedDisableProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableProcess
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "processStateError",
        "event": "failed disable process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable process error",
        "classDescription": "class contained all basic information/functinality of a failed disable process error"
    }

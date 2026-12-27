"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedActivateProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProcess
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processStateError",
        "event": "failed activate process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate process error",
        "classDescription": "class contained all basic information/functinality of a failed activate process error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedChangeProcessPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProcessPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProcessPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProcessPriority
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "processStateError",
        "event": "failed change process priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change process priority error",
        "classDescription": "class contained all basic information/functinality of a failed change process priority error"
    }

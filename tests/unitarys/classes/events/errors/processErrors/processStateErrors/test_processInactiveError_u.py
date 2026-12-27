"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessInactiveError
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processStateError",
        "event": "process inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of process inactive error",
        "classDescription": "class contained all basic information/functinality of a process inactive error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessActiveError
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "processStateError",
        "event": "process active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of process active error",
        "classDescription": "class contained all basic information/functinality of a process active error"
    }

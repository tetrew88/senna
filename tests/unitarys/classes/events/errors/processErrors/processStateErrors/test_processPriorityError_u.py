"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessPriorityError
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "processStateError",
        "event": "process priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of process priority error",
        "classDescription": "class contained all basic information/functinality of a process priority error"
    }

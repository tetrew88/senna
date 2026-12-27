"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessStateError
    target = ProcessTarget()
    mothers = (ClassStateError, ProcessError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processStateError",
        "event": "process state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process state error",
        "classDescription": "class contained all basic information/functinality of all process state error of the core"
    }

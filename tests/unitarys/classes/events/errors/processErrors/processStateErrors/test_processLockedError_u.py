"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessLockedError
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processStateError",
        "event": "process locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of process locked error",
        "classDescription": "class contained all basic information/functinality of a process locked error"
    }

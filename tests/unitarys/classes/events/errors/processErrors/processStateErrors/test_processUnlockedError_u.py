"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessUnlockedError
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processStateError",
        "event": "process unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of process unlocked error",
        "classDescription": "class contained all basic information/functinality of a process unlocked error"
    }

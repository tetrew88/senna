"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerUnlockedError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskManagerStateError",
        "event": "programmed task manager unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task manager unlocked error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager unlocked error"
    }

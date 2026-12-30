"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskUnlockedError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskStateError",
        "event": "programmed task unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task unlocked error",
        "classDescription": "class contained all basic information/functinality of a programmed task unlocked error"
    }

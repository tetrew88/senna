"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskLockedError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskStateError",
        "event": "programmed task locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of programmed task locked error",
        "classDescription": "class contained all basic information/functinality of a programmed task locked error"
    }

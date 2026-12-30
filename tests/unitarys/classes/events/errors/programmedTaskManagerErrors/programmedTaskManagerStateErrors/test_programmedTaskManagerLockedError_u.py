"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerLockedError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskManagerStateError",
        "event": "programmed task manager locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of programmed task manager locked error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager locked error"
    }

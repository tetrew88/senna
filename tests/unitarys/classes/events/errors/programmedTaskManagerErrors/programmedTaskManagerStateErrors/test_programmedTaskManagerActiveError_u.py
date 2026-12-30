"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerActiveError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskManagerStateError",
        "event": "programmed task manager active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task manager active error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager active error"
    }

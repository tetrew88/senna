"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerReadOnlyError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskManagerStateError",
        "event": "programmed task manager read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task manager read only error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager read only error"
    }

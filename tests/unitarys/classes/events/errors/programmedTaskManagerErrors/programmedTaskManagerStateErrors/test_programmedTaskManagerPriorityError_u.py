"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerPriorityError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "programmedTaskManagerStateError",
        "event": "programmed task manager priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task manager priority error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager priority error"
    }

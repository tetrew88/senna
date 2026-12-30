"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskPriorityError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "programmedTaskStateError",
        "event": "programmed task priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task priority error",
        "classDescription": "class contained all basic information/functinality of a programmed task priority error"
    }

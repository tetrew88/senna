"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedUnlockProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskStateError",
        "event": "failed unlock programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed unlock programmed task error"
    }

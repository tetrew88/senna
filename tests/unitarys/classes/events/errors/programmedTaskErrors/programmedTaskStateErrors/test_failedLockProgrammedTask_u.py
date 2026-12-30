"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedLockProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskStateError",
        "event": "failed lock programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed lock programmed task error"
    }

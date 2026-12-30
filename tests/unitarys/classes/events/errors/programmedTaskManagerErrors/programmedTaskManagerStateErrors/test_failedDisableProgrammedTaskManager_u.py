"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedDisableProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskManagerStateError",
        "event": "failed disable programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed disable programmed task manager error"
    }

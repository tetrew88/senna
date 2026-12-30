"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedActivateProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskManagerStateError",
        "event": "failed activate programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed activate programmed task manager error"
    }

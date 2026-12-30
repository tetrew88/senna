"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.failedInspectProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "programmedTaskManagerAccessError",
        "event": "failed inspect programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed inspect programmed task manager error"
    }

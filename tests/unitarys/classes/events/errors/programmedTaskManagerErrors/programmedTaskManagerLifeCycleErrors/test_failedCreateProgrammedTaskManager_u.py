"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedCreateProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleError",
        "event": "failed create programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed create programmed task manager error"
    }

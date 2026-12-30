"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedCloneProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleError",
        "event": "failed clone programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed clone programmed task manager error"
    }

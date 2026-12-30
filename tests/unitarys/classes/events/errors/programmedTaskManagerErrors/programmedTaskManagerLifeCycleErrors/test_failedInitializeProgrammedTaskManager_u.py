"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedInitializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleError",
        "event": "failed initialize programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed initialize programmed task manager error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedUpdateProgrammedTaskManagerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskManagerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskManagerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskManagerTimeToLive
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleError",
        "event": "failed update programmed task manager time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task manager time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task manager time to live error"
    }

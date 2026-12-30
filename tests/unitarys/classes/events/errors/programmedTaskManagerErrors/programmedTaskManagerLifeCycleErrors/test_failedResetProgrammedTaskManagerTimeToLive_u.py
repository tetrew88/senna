"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedResetProgrammedTaskManagerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProgrammedTaskManagerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProgrammedTaskManagerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProgrammedTaskManagerTimeToLive
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleError",
        "event": "failed reset programmed task manager time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset programmed task manager time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset programmed task manager time to live error"
    }

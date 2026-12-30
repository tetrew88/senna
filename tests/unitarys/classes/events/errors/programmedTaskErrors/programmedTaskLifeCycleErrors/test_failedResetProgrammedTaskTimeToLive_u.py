"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedResetProgrammedTaskTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProgrammedTaskTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProgrammedTaskTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProgrammedTaskTimeToLive
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleError",
        "event": "failed reset programmed task time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset programmed task time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset programmed task time to live error"
    }

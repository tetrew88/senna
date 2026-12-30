"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedUpdateProgrammedTaskTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskTimeToLive
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleError",
        "event": "failed update programmed task time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task time to live error"
    }

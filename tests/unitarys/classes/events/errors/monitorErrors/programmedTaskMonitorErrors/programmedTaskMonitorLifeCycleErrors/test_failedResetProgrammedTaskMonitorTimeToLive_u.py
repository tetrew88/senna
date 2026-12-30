"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedResetProgrammedTaskMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProgrammedTaskMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProgrammedTaskMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProgrammedTaskMonitorTimeToLive
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, ProgrammedTaskMonitorLifeCycleError)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleError",
        "event": "failed reset programmed task monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset programmed task monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset programmed task monitor time to live error"
    }

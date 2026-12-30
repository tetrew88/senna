"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedUpdateProgrammedTaskMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskMonitorTimeToLive
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, ProgrammedTaskMonitorLifeCycleError)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleError",
        "event": "failed update programmed task monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task monitor time to live error"
    }

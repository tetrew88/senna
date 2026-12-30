"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedCreateProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedCreateMonitor, ProgrammedTaskMonitorLifeCycleError)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleError",
        "event": "failed create programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create programmed task monitor error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedStopProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedStopMonitor, ProgrammedTaskMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "programmedTaskMonitorOperationError",
        "event": "failed stop programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop programmed task monitor error"
    }

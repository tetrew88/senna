"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedStartProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedStartMonitor, ProgrammedTaskMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "programmedTaskMonitorOperationError",
        "event": "failed start programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start programmed task monitor error"
    }

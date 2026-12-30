"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedCheckProgrammedTasks import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProgrammedTasks_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTasks

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProgrammedTasks
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, ProgrammedTaskMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "programmedTaskMonitorOperationError",
        "event": "failed check programmed tasks",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed tasks error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed tasks error"
    }

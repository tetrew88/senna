"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedCheckProcesses import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProcesses_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcesses

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProcesses
    target = ProcessMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, ProcessMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "processMonitorOperationError",
        "event": "failed check processes",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check processes error",
        "classDescription": "class contained all basic information/functinality of a failed check processes error"
    }

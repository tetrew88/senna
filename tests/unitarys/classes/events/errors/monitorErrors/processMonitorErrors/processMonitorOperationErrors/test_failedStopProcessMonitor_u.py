"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedStopProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedStopMonitor, ProcessMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "processMonitorOperationError",
        "event": "failed stop process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop process monitor error"
    }

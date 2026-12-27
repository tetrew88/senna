"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedStopSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedStopMonitor, SystemMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "systemMonitorOperationError",
        "event": "failed stop system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop system monitor error"
    }

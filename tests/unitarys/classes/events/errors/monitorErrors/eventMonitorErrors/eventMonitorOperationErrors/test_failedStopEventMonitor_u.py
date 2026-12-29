"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedStopEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedStopMonitor, EventMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "eventMonitorOperationError",
        "event": "failed stop event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop event monitor error"
    }

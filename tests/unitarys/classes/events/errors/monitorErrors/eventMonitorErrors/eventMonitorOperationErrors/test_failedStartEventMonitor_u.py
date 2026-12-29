"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedStartEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedStartMonitor, EventMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "eventMonitorOperationError",
        "event": "failed start event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start event monitor error"
    }

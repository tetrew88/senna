"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedStopMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedStopMonitor, MeasureMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "measureMonitorOperationError",
        "event": "failed stop measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop measure monitor error"
    }
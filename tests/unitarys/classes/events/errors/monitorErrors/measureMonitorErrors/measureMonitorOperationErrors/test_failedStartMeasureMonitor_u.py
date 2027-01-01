"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedStartMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedStartMonitor, MeasureMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "measureMonitorOperationError",
        "event": "failed start measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start measure monitor error"
    }
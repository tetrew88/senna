"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedCreateMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedCreateMonitor, MeasureMonitorLifeCycleError)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleError",
        "event": "failed create measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create measure monitor error"
    }
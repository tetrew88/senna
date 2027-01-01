"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedUpdateMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedUpdateMonitor, MeasureMonitorLifeCycleError)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleError",
        "event": "failed update measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update measure monitor error"
    }
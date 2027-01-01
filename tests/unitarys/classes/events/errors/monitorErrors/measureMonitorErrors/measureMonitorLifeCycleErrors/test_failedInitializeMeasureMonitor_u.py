"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedInitializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedInitializeMonitor, MeasureMonitorLifeCycleError)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleError",
        "event": "failed initialize measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize measure monitor error"
    }
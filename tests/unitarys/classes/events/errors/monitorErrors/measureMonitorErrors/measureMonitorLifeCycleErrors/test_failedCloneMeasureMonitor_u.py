"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedCloneMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedCloneMonitor, MeasureMonitorLifeCycleError)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleError",
        "event": "failed clone measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone measure monitor error"
    }
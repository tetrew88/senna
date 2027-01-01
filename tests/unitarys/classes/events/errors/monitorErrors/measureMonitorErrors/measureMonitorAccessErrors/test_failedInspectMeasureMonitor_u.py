"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.failedInspectMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedInspectMonitor, MeasureMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "measureMonitorAccessError",
        "event": "failed inspect measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect measure monitor error"
    }
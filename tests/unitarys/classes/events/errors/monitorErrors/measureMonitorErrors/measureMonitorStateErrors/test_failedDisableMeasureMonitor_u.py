"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedDisableMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedDisableMonitor, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureMonitorStateError",
        "event": "failed disable measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable measure monitor error"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedLockMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedLockMonitor, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureMonitorStateError",
        "event": "failed lock measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock measure monitor error"
    }
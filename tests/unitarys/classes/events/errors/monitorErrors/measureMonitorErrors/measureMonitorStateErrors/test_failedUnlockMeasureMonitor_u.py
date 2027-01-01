"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedUnlockMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedUnlockMonitor, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureMonitorStateError",
        "event": "failed unlock measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock measure monitor error"
    }
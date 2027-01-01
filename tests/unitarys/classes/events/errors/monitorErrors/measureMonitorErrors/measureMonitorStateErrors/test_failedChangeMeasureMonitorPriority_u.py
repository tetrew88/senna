"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedChangeMeasureMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeMeasureMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeMeasureMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeMeasureMonitorPriority
    target = MeasureMonitorTarget()
    mothers = (FailedChangeMonitorPriority, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "measureMonitorStateError",
        "event": "failed change measure monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change measure monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change measure monitor priority error"
    }
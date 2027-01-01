"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedActivateMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedActivateMonitor, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureMonitorStateError",
        "event": "failed activate measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate measure monitor error"
    }
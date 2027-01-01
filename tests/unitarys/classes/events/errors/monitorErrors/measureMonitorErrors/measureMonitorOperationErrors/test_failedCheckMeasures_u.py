"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedCheckMeasures import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMeasures_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMeasures

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMeasures
    target = MeasureMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, MeasureMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "measureMonitorOperationError",
        "event": "failed check measures",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check measures error",
        "classDescription": "class contained all basic information/functinality of a failed check measures error"
    }
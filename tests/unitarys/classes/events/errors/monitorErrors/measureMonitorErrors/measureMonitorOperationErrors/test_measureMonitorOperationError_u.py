"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.measureMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorOperationError
    target = MeasureMonitorTarget()
    mothers = (MonitorOperationError, MeasureMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "measureMonitorOperationError",
        "event": "measure monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor operation error",
        "classDescription": "class contained all basic information/functinality of a measure monitor operation error"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorStateError
    target = MeasureMonitorTarget()
    mothers = (MonitorStateError, MeasureMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "measureMonitorStateError",
        "event": "measure monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor state error",
        "classDescription": "class contained all basic information/functinality of a measure monitor state error"
    }
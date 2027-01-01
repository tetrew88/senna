"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorInactiveError
    target = MeasureMonitorTarget()
    mothers = (MonitorInactiveError, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureMonitorStateError",
        "event": "measure monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of measure monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a measure monitor inactive error"
    }
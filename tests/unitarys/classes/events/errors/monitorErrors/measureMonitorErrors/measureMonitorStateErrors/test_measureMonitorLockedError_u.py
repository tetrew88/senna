"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorLockedError
    target = MeasureMonitorTarget()
    mothers = (MonitorLockedError, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureMonitorStateError",
        "event": "measure monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of measure monitor locked error",
        "classDescription": "class contained all basic information/functinality of a measure monitor locked error"
    }
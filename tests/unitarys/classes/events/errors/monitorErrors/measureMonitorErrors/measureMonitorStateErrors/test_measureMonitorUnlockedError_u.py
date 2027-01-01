"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorUnlockedError
    target = MeasureMonitorTarget()
    mothers = (MonitorUnlockedError, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureMonitorStateError",
        "event": "measure monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of measure monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a measure monitor unlocked error"
    }
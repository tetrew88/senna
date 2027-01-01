"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorActiveError
    target = MeasureMonitorTarget()
    mothers = (MonitorActiveError, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureMonitorStateError",
        "event": "measure monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of measure monitor active error",
        "classDescription": "class contained all basic information/functinality of a measure monitor active error"
    }
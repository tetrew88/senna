"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorReadOnlyError
    target = MeasureMonitorTarget()
    mothers = (MonitorReadOnlyError, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureMonitorStateError",
        "event": "measure monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of measure monitor read only error",
        "classDescription": "class contained all basic information/functinality of a measure monitor read only error"
    }
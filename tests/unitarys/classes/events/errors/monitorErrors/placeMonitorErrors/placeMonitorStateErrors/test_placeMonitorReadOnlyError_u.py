"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorReadOnlyError
    target = PlaceMonitorTarget()
    mothers = (MonitorReadOnlyError, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeMonitorStateError",
        "event": "place monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of place monitor read only error",
        "classDescription": "class contained all basic information/functinality of a place monitor read only error"
    }
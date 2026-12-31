"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorActiveError
    target = PlaceMonitorTarget()
    mothers = (MonitorActiveError, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeMonitorStateError",
        "event": "place monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of place monitor active error",
        "classDescription": "class contained all basic information/functinality of a place monitor active error"
    }
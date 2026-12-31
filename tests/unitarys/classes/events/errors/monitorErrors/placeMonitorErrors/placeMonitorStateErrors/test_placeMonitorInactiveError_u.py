"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorInactiveError
    target = PlaceMonitorTarget()
    mothers = (MonitorInactiveError, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeMonitorStateError",
        "event": "place monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of place monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a place monitor inactive error"
    }
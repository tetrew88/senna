"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorLockedError
    target = PlaceMonitorTarget()
    mothers = (MonitorLockedError, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeMonitorStateError",
        "event": "place monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of place monitor locked error",
        "classDescription": "class contained all basic information/functinality of a place monitor locked error"
    }
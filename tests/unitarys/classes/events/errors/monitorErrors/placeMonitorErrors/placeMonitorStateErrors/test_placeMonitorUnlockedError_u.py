"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorUnlockedError
    target = PlaceMonitorTarget()
    mothers = (MonitorUnlockedError, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeMonitorStateError",
        "event": "place monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of place monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a place monitor unlocked error"
    }
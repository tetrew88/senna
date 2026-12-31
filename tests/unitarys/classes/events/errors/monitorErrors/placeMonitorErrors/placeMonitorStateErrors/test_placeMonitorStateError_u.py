"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.placeMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorStateError
    target = PlaceMonitorTarget()
    mothers = (MonitorStateError, PlaceMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "placeMonitorStateError",
        "event": "place monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor state error",
        "classDescription": "class contained all basic information/functinality of a place monitor state error"
    }
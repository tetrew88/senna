"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedChangePlaceMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePlaceMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePlaceMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePlaceMonitorState
    target = PlaceMonitorTarget()
    mothers = (FailedChangeMonitorState, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "placeMonitorStateError",
        "event": "failed change place monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change place monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change place monitor state error"
    }
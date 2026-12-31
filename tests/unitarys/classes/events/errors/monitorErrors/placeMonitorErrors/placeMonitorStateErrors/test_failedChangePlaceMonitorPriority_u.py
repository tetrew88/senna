"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedChangePlaceMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePlaceMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePlaceMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePlaceMonitorPriority
    target = PlaceMonitorTarget()
    mothers = (FailedChangeMonitorPriority, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "placeMonitorStateError",
        "event": "failed change place monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change place monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change place monitor priority error"
    }
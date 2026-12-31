"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedDisablePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisablePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisablePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisablePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedDisableMonitor, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeMonitorStateError",
        "event": "failed disable place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable place monitor error"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedUnlockPlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockPlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockPlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockPlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedUnlockMonitor, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeMonitorStateError",
        "event": "failed unlock place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock place monitor error"
    }
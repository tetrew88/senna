"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedLockPlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockPlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockPlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockPlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedLockMonitor, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeMonitorStateError",
        "event": "failed lock place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock place monitor error"
    }
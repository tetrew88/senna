"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedActivatePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivatePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivatePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivatePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedActivateMonitor, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeMonitorStateError",
        "event": "failed activate place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate place monitor error"
    }
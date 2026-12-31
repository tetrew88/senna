"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedStopPlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopPlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopPlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopPlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedStopMonitor, PlaceMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "placeMonitorOperationError",
        "event": "failed stop place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop place monitor error"
    }
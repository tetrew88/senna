"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedStartPlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartPlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartPlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartPlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedStartMonitor, PlaceMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "placeMonitorOperationError",
        "event": "failed start place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start place monitor error"
    }
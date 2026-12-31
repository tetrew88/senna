"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.placeMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorOperationError
    target = PlaceMonitorTarget()
    mothers = (MonitorOperationError, PlaceMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "placeMonitorOperationError",
        "event": "place monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor operation error",
        "classDescription": "class contained all basic information/functinality of a place monitor operation error"
    }
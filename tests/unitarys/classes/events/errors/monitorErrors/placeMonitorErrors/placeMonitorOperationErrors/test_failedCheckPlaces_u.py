"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedCheckPlaces import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPlaces_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaces

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPlaces
    target = PlaceMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, PlaceMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "placeMonitorOperationError",
        "event": "failed check places",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check places error",
        "classDescription": "class contained all basic information/functinality of a failed check places error"
    }
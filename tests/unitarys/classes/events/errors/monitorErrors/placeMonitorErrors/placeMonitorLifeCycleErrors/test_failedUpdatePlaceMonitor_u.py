"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedUpdatePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedUpdateMonitor, PlaceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleError",
        "event": "failed update place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update place monitor error"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedCreatePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreatePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreatePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreatePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedCreateMonitor, PlaceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleError",
        "event": "failed create place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create place monitor error"
    }
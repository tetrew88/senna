"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedInitializePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedInitializeMonitor, PlaceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleError",
        "event": "failed initialize place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize place monitor error"
    }
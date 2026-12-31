"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedClonePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedClonePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedClonePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedClonePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedCloneMonitor, PlaceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleError",
        "event": "failed clone place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone place monitor error"
    }
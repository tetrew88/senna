"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedUpdatePlaceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlaceMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlaceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlaceMonitorTimeToLive
    target = PlaceMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, PlaceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleError",
        "event": "failed update place monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update place monitor time to live error"
    }
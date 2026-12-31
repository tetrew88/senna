"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.failedResetPlaceMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetPlaceMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetPlaceMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetPlaceMonitorTimeToLive
    target = PlaceMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, PlaceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleError",
        "event": "failed reset place monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset place monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset place monitor time to live error"
    }
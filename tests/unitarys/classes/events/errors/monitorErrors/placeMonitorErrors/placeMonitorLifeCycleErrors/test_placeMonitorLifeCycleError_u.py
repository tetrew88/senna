"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.placeMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorLifeCycleError
    target = PlaceMonitorTarget()
    mothers = (MonitorLifeCycleError, PlaceMonitorError)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleError",
        "event": "place monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a place monitor life cycle error"
    }
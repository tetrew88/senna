"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorLifeCycleErrors.placeMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorExpiredError
    target = PlaceMonitorTarget()
    mothers = (MonitorExpiredError, PlaceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleError",
        "event": "place monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of place monitor expired error",
        "classDescription": "class contained all basic information/functinality of a place monitor expired error"
    }
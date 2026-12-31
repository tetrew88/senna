"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorError
    target = PlaceMonitorTarget()
    mothers = (PlaceMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "placeMonitorError",
        "event": "place monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor error",
        "classDescription": "class contained all basic information/functinality of all place monitor error of the core"
    }
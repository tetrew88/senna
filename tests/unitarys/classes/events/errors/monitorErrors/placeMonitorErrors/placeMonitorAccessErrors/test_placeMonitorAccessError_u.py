"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.placeMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorAccessError
    target = PlaceMonitorTarget()
    mothers = (MonitorAccessError, PlaceMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "placeMonitorAccessError",
        "event": "place monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of place monitor access error",
        "classDescription": "class contained all basic information/functinality of a place monitor access error"
    }
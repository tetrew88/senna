"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.placeMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorAccessDenied
    target = PlaceMonitorTarget()
    mothers = (MonitorAccessDenied, PlaceMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "placeMonitorAccessError",
        "event": "place monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of place monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a place monitor access denied error"
    }
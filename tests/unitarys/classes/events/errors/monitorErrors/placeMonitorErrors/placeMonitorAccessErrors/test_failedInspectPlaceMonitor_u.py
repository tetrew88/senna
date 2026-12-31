"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.failedInspectPlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectPlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectPlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectPlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedInspectMonitor, PlaceMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "placeMonitorAccessError",
        "event": "failed inspect place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect place monitor error"
    }
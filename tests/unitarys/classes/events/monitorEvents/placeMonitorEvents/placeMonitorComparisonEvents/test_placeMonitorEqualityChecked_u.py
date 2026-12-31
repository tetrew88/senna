"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_placeMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = PlaceMonitorEqualityChecked
    target = PlaceMonitorTarget()
    mothers = (MonitorEqualityChecked, PlaceMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeMonitorComparisonEvent",
        "event": "place monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a place monitor equality checked event"
    }
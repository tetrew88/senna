"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_placeMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PlaceMonitorComparisonEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorComparisonEvent, PlaceMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeMonitorComparisonEvent",
        "event": "place monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a place monitor comparison event"
    }
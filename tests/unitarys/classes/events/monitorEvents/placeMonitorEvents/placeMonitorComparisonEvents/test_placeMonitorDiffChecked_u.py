"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_placeMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = PlaceMonitorDiffChecked
    target = PlaceMonitorTarget()
    mothers = (MonitorDiffChecked, PlaceMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeMonitorComparisonEvent",
        "event": "place monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a place monitor diff checked event"
    }
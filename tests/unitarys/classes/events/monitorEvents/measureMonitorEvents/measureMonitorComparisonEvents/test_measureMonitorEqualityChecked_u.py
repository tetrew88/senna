"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_measureMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = MeasureMonitorEqualityChecked
    target = MeasureMonitorTarget()
    mothers = (MonitorEqualityChecked, MeasureMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureMonitorComparisonEvent",
        "event": "measure monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a measure monitor equality checked event"
    }
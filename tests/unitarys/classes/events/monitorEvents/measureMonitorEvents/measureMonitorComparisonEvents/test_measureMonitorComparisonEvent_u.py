"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorComparisonEvents.measureMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_measureMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = MeasureMonitorComparisonEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorComparisonEvent, MeasureMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureMonitorComparisonEvent",
        "event": "measure monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a measure monitor comparison event"
    }
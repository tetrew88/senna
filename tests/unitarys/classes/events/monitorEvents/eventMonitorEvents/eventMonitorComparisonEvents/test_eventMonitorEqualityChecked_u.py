"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorComparisonEvents.eventMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_eventMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = EventMonitorEqualityChecked
    target = EventMonitorTarget()
    mothers = (MonitorEqualityChecked, EventMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventMonitorComparisonEvent",
        "event": "event monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of an event monitor equality checked event"
    }

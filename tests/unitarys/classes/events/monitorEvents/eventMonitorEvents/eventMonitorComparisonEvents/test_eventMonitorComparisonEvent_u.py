"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorComparisonEvents.eventMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_eventMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EventMonitorComparisonEvent
    target = EventMonitorTarget()
    mothers = (MonitorComparisonEvent, EventMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventMonitorComparisonEvent",
        "event": "event monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor comparison event",
        "classDescription": "class contained all basic information/functinality of an event monitor comparison event"
    }

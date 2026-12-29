"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorComparisonEvents.eventMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_eventMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = EventMonitorDiffChecked
    target = EventMonitorTarget()
    mothers = (MonitorDiffChecked, EventMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventMonitorComparisonEvent",
        "event": "event monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of an event monitor diff checked event"
    }

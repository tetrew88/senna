"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorInspected
    target = EventMonitorTarget()
    mothers = (MonitorInspected, EventMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "eventMonitorAccessEvent",
        "event": "event monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor inspected event",
        "classDescription": "class contained all basic information/functinality of an event monitor inspected event"
    }

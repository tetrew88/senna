"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorAccessEvent
    target = EventMonitorTarget()
    mothers = (MonitorAccessEvent, EventMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "eventMonitorAccessEvent",
        "event": "event monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor access event",
        "classDescription": "class contained all basic information/functinality of an event monitor access event"
    }

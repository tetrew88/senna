"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventMonitorAlertEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorAlertEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorAlertEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorAlertEvent
    target = EventMonitorTarget()
    mothers = (EventMonitorEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "event monitor alert event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor alert event",
        "classDescription": "class contained all basic information/functinality of an event monitor alert event"
    }

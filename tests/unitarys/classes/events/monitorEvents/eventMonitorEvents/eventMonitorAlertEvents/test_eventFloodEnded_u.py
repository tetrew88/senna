"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodEnded import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventFloodEnded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventFloodEnded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventFloodEnded
    target = EventMonitorTarget()
    mothers = (EventMonitorAlertEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "event flood ended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event flood ended event",
        "classDescription": "class contained all basic information/functinality of an event flood ended event"
    }

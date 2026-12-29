"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodDetected import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventFloodDetected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventFloodDetected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventFloodDetected
    target = EventMonitorTarget()
    mothers = (EventMonitorAlertEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "event flood detected",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of event flood detected event",
        "classDescription": "class contained all basic information/functinality of an event flood detected event"
    }

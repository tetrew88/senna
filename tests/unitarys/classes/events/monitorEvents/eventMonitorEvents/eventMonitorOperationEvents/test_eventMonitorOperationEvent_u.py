"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorOperationEvent
    target = EventMonitorTarget()
    mothers = (MonitorOperationEvent, EventMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "eventMonitorOperationEvent",
        "event": "event monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor operation event",
        "classDescription": "class contained all basic information/functinality of an event monitor operation event"
    }

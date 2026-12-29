"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorStarted
    target = EventMonitorTarget()
    mothers = (MonitorStarted, EventMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "eventMonitorOperationEvent",
        "event": "event monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor started event",
        "classDescription": "class contained all basic information/functinality of an event monitor started event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorStopped
    target = EventMonitorTarget()
    mothers = (MonitorStopped, EventMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "eventMonitorOperationEvent",
        "event": "event monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor stopped event",
        "classDescription": "class contained all basic information/functinality of an event monitor stopped event"
    }

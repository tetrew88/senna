"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorStateEvent
    target = EventMonitorTarget()
    mothers = (MonitorStateEvent, EventMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor state event",
        "classDescription": "class contained all basic information/functinality of an event monitor state event"
    }

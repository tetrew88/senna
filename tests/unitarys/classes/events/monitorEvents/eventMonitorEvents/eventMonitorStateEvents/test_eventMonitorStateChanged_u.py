"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorStateChanged
    target = EventMonitorTarget()
    mothers = (MonitorStateChanged, EventMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor state changed event",
        "classDescription": "class contained all basic information/functinality of an event monitor state changed event"
    }

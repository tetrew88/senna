"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorPriorityChanged
    target = EventMonitorTarget()
    mothers = (MonitorPriorityChanged, EventMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "eventMonitorStateEvent",
        "event": "event monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of an event monitor priority changed event"
    }

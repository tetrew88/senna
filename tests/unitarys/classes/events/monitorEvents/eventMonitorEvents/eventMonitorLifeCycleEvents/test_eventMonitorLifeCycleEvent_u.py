"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorLifeCycleEvent
    target = EventMonitorTarget()
    mothers = (MonitorLifeCycleEvent, EventMonitorEvent)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleEvent",
        "event": "event monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of an event monitor life cycle event"
    }

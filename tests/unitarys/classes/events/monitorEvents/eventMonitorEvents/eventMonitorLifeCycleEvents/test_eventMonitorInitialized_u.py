"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorInitialized
    target = EventMonitorTarget()
    mothers = (MonitorInitialized, EventMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleEvent",
        "event": "event monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor initialized event",
        "classDescription": "class contained all basic information/functinality of an event monitor initialized event"
    }

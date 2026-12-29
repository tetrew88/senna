"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorCreated
    target = EventMonitorTarget()
    mothers = (MonitorCreated, EventMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleEvent",
        "event": "event monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor created event",
        "classDescription": "class contained all basic information/functinality of an event monitor created event"
    }

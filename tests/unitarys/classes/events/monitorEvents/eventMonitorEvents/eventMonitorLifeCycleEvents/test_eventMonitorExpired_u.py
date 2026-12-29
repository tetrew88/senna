"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorExpired
    target = EventMonitorTarget()
    mothers = (MonitorExpired, EventMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleEvent",
        "event": "event monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor expired event",
        "classDescription": "class contained all basic information/functinality of an event monitor expired event"
    }

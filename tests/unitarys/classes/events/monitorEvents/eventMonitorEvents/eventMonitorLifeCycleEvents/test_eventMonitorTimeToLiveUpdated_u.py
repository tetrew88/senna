"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorTimeToLiveUpdated
    target = EventMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, EventMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "eventMonitorLifeCycleEvent",
        "event": "event monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of an event monitor time to live updated event"
    }

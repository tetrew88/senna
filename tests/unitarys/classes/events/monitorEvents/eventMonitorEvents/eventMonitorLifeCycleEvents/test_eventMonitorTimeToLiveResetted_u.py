"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorTimeToLiveResetted
    target = EventMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, EventMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "eventMonitorLifeCycleEvent",
        "event": "event monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an event monitor time to live resetted event"
    }

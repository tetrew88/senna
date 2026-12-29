"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorEvent
    target = EventMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "eventMonitorEvent",
        "event": "event monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor event",
        "classDescription": "class contained all basic information/functinality of all event monitor event of the core"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorMetadataEvent
    target = EventMonitorTarget()
    mothers = (MonitorMetadataEvent, EventMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "eventMonitorMetadataEvent",
        "event": "event monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor metadata event",
        "classDescription": "class contained all basic information/functinality of an event monitor metadata event"
    }

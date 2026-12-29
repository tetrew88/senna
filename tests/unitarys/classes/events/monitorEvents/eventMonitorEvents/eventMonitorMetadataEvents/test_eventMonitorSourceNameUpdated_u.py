"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorSourceNameUpdated
    target = EventMonitorTarget()
    mothers = (MonitorSourceNameUpdated, EventMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "eventMonitorMetadataEvent",
        "event": "event monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of an event monitor source name updated event"
    }

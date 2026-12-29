"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorIdentityUpdated
    target = EventMonitorTarget()
    mothers = (MonitorIdentityUpdated, EventMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "eventMonitorMetadataEvent",
        "event": "event monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of an event monitor identity updated event"
    }

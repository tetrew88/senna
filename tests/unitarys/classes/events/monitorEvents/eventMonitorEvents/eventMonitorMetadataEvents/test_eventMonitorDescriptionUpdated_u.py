"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorDescriptionUpdated
    target = EventMonitorTarget()
    mothers = (MonitorDescriptionUpdated, EventMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "eventMonitorMetadataEvent",
        "event": "event monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor description updated event",
        "classDescription": "class contained all basic information/functinality of an event monitor description updated event"
    }

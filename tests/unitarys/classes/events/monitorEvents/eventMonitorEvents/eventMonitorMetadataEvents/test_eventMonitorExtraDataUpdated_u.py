"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorExtraDataUpdated
    target = EventMonitorTarget()
    mothers = (MonitorExtraDataUpdated, EventMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "eventMonitorMetadataEvent",
        "event": "event monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of an event monitor extra data updated event"
    }

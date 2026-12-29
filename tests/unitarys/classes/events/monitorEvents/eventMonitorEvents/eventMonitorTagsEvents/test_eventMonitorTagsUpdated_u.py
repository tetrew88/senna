"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorTagsUpdated
    target = EventMonitorTarget()
    mothers = (MonitorTagsUpdated, EventMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "eventMonitorTagsEvent",
        "event": "event monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of an event monitor tags updated event"
    }

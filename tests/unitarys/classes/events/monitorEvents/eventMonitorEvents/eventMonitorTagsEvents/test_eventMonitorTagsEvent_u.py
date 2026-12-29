"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorTagsEvent
    target = EventMonitorTarget()
    mothers = (MonitorTagsEvent, EventMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "eventMonitorTagsEvent",
        "event": "event monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor tags event",
        "classDescription": "class contained all basic information/functinality of an event monitor tags event"
    }

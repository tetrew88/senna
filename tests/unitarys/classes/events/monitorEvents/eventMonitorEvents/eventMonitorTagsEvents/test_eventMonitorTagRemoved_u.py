"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorTagRemoved
    target = EventMonitorTarget()
    mothers = (MonitorTagRemoved, EventMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "eventMonitorTagsEvent",
        "event": "event monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of an event monitor tag removed event"
    }

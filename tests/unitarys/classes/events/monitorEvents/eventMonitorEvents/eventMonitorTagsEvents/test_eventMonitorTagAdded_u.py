"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorTagAdded
    target = EventMonitorTarget()
    mothers = (MonitorTagAdded, EventMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "eventMonitorTagsEvent",
        "event": "event monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor tag added event",
        "classDescription": "class contained all basic information/functinality of an event monitor tag added event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTagsEvent
    target = EventTarget()
    mothers = (ClassTagsEvent, EventEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "eventTagsEvent",
        "event": "event tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event tags event",
        "classDescription": "class contained all basic information/functinality of an event tags event"
    }

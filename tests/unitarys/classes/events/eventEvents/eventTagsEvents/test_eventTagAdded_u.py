"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTagAdded
    target = EventTarget()
    mothers = (EventTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "eventTagsEvent",
        "event": "event tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event tag added event",
        "classDescription": "class contained all basic information/functinality of an event tag added event"
    }

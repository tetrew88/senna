"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTagRemoved
    target = EventTarget()
    mothers = (EventTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "eventTagsEvent",
        "event": "event tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event tag removed event",
        "classDescription": "class contained all basic information/functinality of an event tag removed event"
    }

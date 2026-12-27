"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTagsUpdated
    target = EventTarget()
    mothers = (EventTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "eventTagsEvent",
        "event": "event tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event tags updated event",
        "classDescription": "class contained all basic information/functinality of an event tags updated event"
    }

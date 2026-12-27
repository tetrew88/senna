"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMetadataEvent
    target = EventTarget()
    mothers = (ClassMetadataEvent, EventEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "eventMetadataEvent",
        "event": "event metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event metadata event",
        "classDescription": "class contained all basic information/functinality of an event metadata event"
    }

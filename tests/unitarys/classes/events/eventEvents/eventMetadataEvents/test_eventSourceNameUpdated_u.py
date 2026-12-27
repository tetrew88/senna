"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventSourceNameUpdated
    target = EventTarget()
    mothers = (EventMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "eventMetadataEvent",
        "event": "event source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event source name updated event",
        "classDescription": "class contained all basic information/functinality of an event source name updated event"
    }

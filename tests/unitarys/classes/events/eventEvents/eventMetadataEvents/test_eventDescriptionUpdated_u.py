"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventDescriptionUpdated
    target = EventTarget()
    mothers = (EventMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "eventMetadataEvent",
        "event": "event description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event description updated event",
        "classDescription": "class contained all basic information/functinality of an event description updated event"
    }

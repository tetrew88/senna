"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventIdentityUpdated
    target = EventTarget()
    mothers = (EventMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "eventMetadataEvent",
        "event": "event identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event identity updated event",
        "classDescription": "class contained all basic information/functinality of an event identity updated event"
    }

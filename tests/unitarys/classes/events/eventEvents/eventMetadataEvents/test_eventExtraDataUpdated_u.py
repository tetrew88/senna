"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventExtraDataUpdated
    target = EventTarget()
    mothers = (EventMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "eventMetadataEvent",
        "event": "event extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event extra data updated event",
        "classDescription": "class contained all basic information/functinality of an event extra data updated event"
    }

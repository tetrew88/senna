"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostMetadataEvent
    target = ExternalHostTarget()
    mothers = (HostMetadataEvent, ExternalHostEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "externalHostMetadataEvent",
        "event": "external host metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host metadata event",
        "classDescription": "class contained all basic information/functinality of an external host metadata event"
    }

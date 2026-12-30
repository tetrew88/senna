"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorMetadataEvent
    target = ExteriorTarget()
    mothers = (PlaceMetadataEvent, ExteriorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "exteriorMetadataEvent",
        "event": "exterior metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior metadata event",
        "classDescription": "class contained all basic information/functinality of an exterior metadata event"
    }
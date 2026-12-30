"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMetadataEvent
    target = PlaceTarget()
    mothers = (ClassMetadataEvent, PlaceEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "placeMetadataEvent",
        "event": "place metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place metadata event",
        "classDescription": "class contained all basic information/functinality of a place metadata event"
    }
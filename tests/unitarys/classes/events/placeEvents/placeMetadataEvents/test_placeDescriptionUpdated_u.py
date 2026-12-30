"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceDescriptionUpdated
    target = PlaceTarget()
    mothers = (PlaceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "placeMetadataEvent",
        "event": "place description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place description updated event",
        "classDescription": "class contained all basic information/functinality of a place description updated event"
    }
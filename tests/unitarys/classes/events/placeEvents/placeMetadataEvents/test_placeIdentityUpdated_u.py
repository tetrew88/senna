"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceIdentityUpdated
    target = PlaceTarget()
    mothers = (PlaceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "placeMetadataEvent",
        "event": "place identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place identity updated event",
        "classDescription": "class contained all basic information/functinality of a place identity updated event"
    }
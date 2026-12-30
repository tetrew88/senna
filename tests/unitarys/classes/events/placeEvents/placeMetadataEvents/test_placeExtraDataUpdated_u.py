"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceExtraDataUpdated
    target = PlaceTarget()
    mothers = (PlaceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "placeMetadataEvent",
        "event": "place extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place extra data updated event",
        "classDescription": "class contained all basic information/functinality of a place extra data updated event"
    }
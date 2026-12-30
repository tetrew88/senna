"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceSourceNameUpdated
    target = PlaceTarget()
    mothers = (PlaceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "placeMetadataEvent",
        "event": "place source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place source name updated event",
        "classDescription": "class contained all basic information/functinality of a place source name updated event"
    }
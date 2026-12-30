"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomSourceNameUpdated
    target = RoomTarget()
    mothers = (PlaceSourceNameUpdated, RoomMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "roomMetadataEvent",
        "event": "room source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room source name updated event",
        "classDescription": "class contained all basic information/functinality of a room source name updated event"
    }
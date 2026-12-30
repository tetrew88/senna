"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomDescriptionUpdated
    target = RoomTarget()
    mothers = (PlaceDescriptionUpdated, RoomMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "roomMetadataEvent",
        "event": "room description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room description updated event",
        "classDescription": "class contained all basic information/functinality of a room description updated event"
    }
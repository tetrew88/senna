"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomIdentityUpdated
    target = RoomTarget()
    mothers = (PlaceIdentityUpdated, RoomMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "roomMetadataEvent",
        "event": "room identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room identity updated event",
        "classDescription": "class contained all basic information/functinality of a room identity updated event"
    }
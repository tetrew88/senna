"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomExtraDataUpdated
    target = RoomTarget()
    mothers = (PlaceExtraDataUpdated, RoomMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "roomMetadataEvent",
        "event": "room extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room extra data updated event",
        "classDescription": "class contained all basic information/functinality of a room extra data updated event"
    }
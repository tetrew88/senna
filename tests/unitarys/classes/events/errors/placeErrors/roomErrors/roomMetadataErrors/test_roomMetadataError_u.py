"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.roomMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomMetadataError
    target = RoomTarget()
    mothers = (PlaceMetadataError, RoomError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "roomMetadataError",
        "event": "room metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of room metadata error",
        "classDescription": "class contained all basic information/functinality of all room metadata error of the core"
    }
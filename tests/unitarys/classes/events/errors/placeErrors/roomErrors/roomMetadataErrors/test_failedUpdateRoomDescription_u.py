"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRoomDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRoomDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRoomDescription
    target = RoomTarget()
    mothers = (FailedUpdatePlaceDescription, RoomMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "roomMetadataError",
        "event": "failed update room description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update room description error",
        "classDescription": "class contained all basic information/functinality of a failed update room description error"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRoomExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRoomExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRoomExtraData
    target = RoomTarget()
    mothers = (FailedUpdatePlaceExtraData, RoomMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "roomMetadataError",
        "event": "failed update room extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update room extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update room extra data error"
    }
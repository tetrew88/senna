"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRoomSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRoomSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRoomSourceName
    target = RoomTarget()
    mothers = (FailedUpdatePlaceSourceName, RoomMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "roomMetadataError",
        "event": "failed update room source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update room source name error",
        "classDescription": "class contained all basic information/functinality of a failed update room source name error"
    }
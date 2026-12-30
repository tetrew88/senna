"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedUpdateRoomTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRoomTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRoomTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRoomTags
    target = RoomTarget()
    mothers = (FailedUpdatePlaceTags, RoomTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "roomTagsError",
        "event": "failed update room tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update room tags error",
        "classDescription": "class contained all basic information/functinality of a failed update room tags error"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedRemoveRoomTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveRoomTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveRoomTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveRoomTag
    target = RoomTarget()
    mothers = (FailedRemovePlaceTag, RoomTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "roomTagsError",
        "event": "failed remove room tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove room tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove room tag error"
    }
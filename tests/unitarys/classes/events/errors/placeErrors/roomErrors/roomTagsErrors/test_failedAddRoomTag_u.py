"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedAddRoomTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddRoomTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddRoomTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddRoomTag
    target = RoomTarget()
    mothers = (FailedAddPlaceTag, RoomTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "roomTagsError",
        "event": "failed add room tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add room tag error",
        "classDescription": "class contained all basic information/functinality of a failed add room tag error"
    }
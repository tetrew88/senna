"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.roomTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomTagsError
    target = RoomTarget()
    mothers = (PlaceTagsError, RoomError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "roomTagsError",
        "event": "room tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of room tags error",
        "classDescription": "class contained all basic information/functinality of all room tags error of the core"
    }
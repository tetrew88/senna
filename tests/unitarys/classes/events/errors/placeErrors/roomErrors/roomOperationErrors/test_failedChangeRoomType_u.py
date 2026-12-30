"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomType import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeRoomType_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeRoomType

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeRoomType
    target = RoomTarget()
    mothers = (FailedChangePlaceType, RoomOperationError)
    defaultValues = {
        "placeAction": "changeType",
        "placeAttributeName": "placeType",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationError",
        "event": "failed change room type",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change room type error",
        "classDescription": "class contained all basic information/functinality of a failed change room type error"
    }
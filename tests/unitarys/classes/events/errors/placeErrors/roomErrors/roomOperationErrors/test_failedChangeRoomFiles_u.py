"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomFiles import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeRoomFiles_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeRoomFiles

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeRoomFiles
    target = RoomTarget()
    mothers = (FailedChangePlaceFiles, RoomOperationError)
    defaultValues = {
        "placeAction": "changeFiles",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationError",
        "event": "failed change room files",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change room files error",
        "classDescription": "class contained all basic information/functinality of a failed change room files error"
    }
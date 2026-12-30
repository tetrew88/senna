"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomDimensions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeRoomDimensions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeRoomDimensions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeRoomDimensions
    target = RoomTarget()
    mothers = (FailedChangePlaceDimensions, RoomOperationError)
    defaultValues = {
        "placeAction": "changeDimensions",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationError",
        "event": "failed change room dimensions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change room dimensions error",
        "classDescription": "class contained all basic information/functinality of a failed change room dimensions error"
    }
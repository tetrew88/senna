"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedRenameRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameRoom
    target = RoomTarget()
    mothers = (FailedRenamePlace, RoomOperationError)
    defaultValues = {
        "placeAction": "rename",
        "placeAttributeName": "placeName",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationError",
        "event": "failed rename room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename room error",
        "classDescription": "class contained all basic information/functinality of a failed rename room error"
    }
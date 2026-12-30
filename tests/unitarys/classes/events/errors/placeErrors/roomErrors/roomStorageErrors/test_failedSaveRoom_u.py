"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedSaveRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveRoom
    target = RoomTarget()
    mothers = (FailedSavePlace, RoomStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "roomStorageError",
        "event": "failed save room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save room error",
        "classDescription": "class contained all basic information/functinality of a failed save room error"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.roomStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomStorageError
    target = RoomTarget()
    mothers = (PlaceStorageError, RoomError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "roomStorageError",
        "event": "room storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of room storage error",
        "classDescription": "class contained all basic information/functinality of all room storage error of the core"
    }
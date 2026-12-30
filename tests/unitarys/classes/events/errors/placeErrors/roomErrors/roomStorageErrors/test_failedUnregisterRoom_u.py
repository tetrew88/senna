"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedUnregisterRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterRoom
    target = RoomTarget()
    mothers = (FailedUnregisterPlace, RoomStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "roomStorageError",
        "event": "failed unregister room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister room error",
        "classDescription": "class contained all basic information/functinality of a failed unregister room error"
    }